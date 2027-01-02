#!/usr/bin/env python3
"""
settle_status_sweep.py — reconcile carried-over markets with their venue's actual state.

Audit 2026-06-12: the vintage union carried live-only markets verbatim, so ~2,768 of
2,876 served status='open' with prices frozen at the prior vintage even though the
venue had finalized them. This sweep queries each carried market's venue and:

  - venue finalized/settled with a result  -> status 'resolved', last_price = settlement
    value (1.0 YES / 0.0 NO), resolve_at/close_at = venue close time
  - venue closed, outcome not determined   -> status 'closed' (price left as last seen)
  - venue still ACTIVE (the fresh pull dropped it on volume/category, not settlement)
    -> stays 'open', last_price refreshed from the venue
  - venue no longer serves it at all       -> close_at past => 'closed', else left alone
    (reported either way)

Target set = markets present in the -linked bundle but absent from the fresh enrichment
output (universe-enriched-full.json) — i.e. exactly the union's carried records.

Dry-run by default; --write applies to web/data/universe-enriched-linked.json.
After --write: rerun patch has no role here, but build_resolution_log.py MUST rerun
(settlement prices now true), then the log re-union, D1 export, R2 upload, deploys.
"""
import json
import re
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
BUNDLE = ROOT / "web/data/universe-enriched-linked.json"
FRESH = ROOT / "web/data/universe-enriched-full.json"

KALSHI = "https://api.elections.kalshi.com/trade-api/v2"
GAMMA = "https://gamma-api.polymarket.com/markets"
HEADERS = {"User-Agent": "clearmarket-fetcher/0.1"}
TIMEOUT = 30
WRITE = "--write" in sys.argv


def poly_closed_time(row):
    """Gamma closedTime arrives as '2026-06-18 00:38:20+00' — normalize to ISO-8601 Z."""
    ct = row.get("closedTime")
    if not ct:
        return None
    ct = str(ct).strip().replace(" ", "T")
    if ct.endswith("+00"):
        ct = ct[:-3] + "Z"
    return ct


def _get(url, params=None):
    for attempt in range(3):
        try:
            r = requests.get(url, params=params, timeout=TIMEOUT, headers=HEADERS)
            if r.status_code == 404:
                return None
            r.raise_for_status()
            return r.json()
        except Exception:
            if attempt == 2:
                return "ERR"
            time.sleep(2 ** attempt)


def _refresh_date(m, field, venue_value, source, stats):
    """Copy a date from the venue onto a still-open market when the venue's differs.

    Only for markets the venue still reports as active. An empty venue value never
    clears ours. The change is recorded in field_provenance so a reader can see the
    date came from a later venue read, not from the original ingest.
    """
    if not venue_value or venue_value == m.get(field):
        return
    m[field] = venue_value
    prov = m.get("field_provenance")
    if isinstance(prov, dict):
        prov[field] = {"source": source, "refreshed_on": TODAY}
    stats["dates_refreshed"] = stats.get("dates_refreshed", 0) + 1


def sweep_kalshi(markets, stats):
    for m in markets:
        data = _get(f"{KALSHI}/markets/{m['platform_market_id']}")
        if data is None:
            # Kalshi moves settled contracts to its archive address and answers 404 on the
            # main one. Reading that 404 as "gone" left early-settled contracts (close date
            # still in the future) open in the bundle: 1,207 found 2026-12-31.
            data = _get(f"{KALSHI}/historical/markets/{m['platform_market_id']}")
        if data == "ERR":
            stats["errors"] += 1
            continue
        if data is None:
            # venue no longer serves it — close it iff its close date has passed
            # Never downgrade a market already recorded as resolved: the venue stops
            # serving old settled markets, and "gone" then is not "closed unsettled".
            # (2026-12-29: 13,014 resolved Kalshi markets were flipped to closed.)
            if m.get("status") == "resolved":
                stats["gone_left"] += 1
            elif (m.get("close_at") or "9999")[:10] < TODAY:
                m["status"] = "closed"
                stats["gone_closed"] += 1
            else:
                stats["gone_left"] += 1
            continue
        k = data.get("market") or data
        if not m.get("open_at") and k.get("open_time"):
            m["open_at"] = k["open_time"]   # listing time: the eligibility screen measures term from it
        vstatus = (k.get("status") or "").lower()
        result = (k.get("result") or "").lower()
        if vstatus in ("finalized", "settled") and result in ("yes", "no"):
            m["status"] = "resolved"
            m["last_price"] = 1.0 if result == "yes" else 0.0
            ct = k.get("close_time") or k.get("expiration_time")
            if ct:
                m["close_at"] = ct
                m["resolve_at"] = ct
            st = k.get("settlement_ts") or k.get("close_time")
            if st:
                m["settled_at"] = st
            stats["resolved"] += 1
        elif vstatus in ("finalized", "settled", "closed"):
            m["status"] = "closed"
            stats["closed"] += 1
        else:  # active — fresh pull dropped it on volume/category, keep it live
            # Kalshi now reports dollars (last_price_dollars); the cents field is gone.
            lpd = k.get("last_price_dollars")
            lp = k.get("last_price")
            if lpd is not None:
                m["last_price"] = float(lpd)
            elif lp is not None:
                m["last_price"] = lp / 100.0
            # The venue moves its dates after listing (an expected expiry is pushed out when
            # the release it waits on slips). Ours were read once, at ingest, and went stale:
            # 146 open Kalshi markets showed a resolve date in the past on 2027-01-02.
            # Same precedence as the ingest: the contract's own expiry, else the estimate.
            _refresh_date(m, "close_at", k.get("close_time"), "native:close_time", stats)
            if k.get("expiration_time"):
                _refresh_date(m, "resolve_at", k["expiration_time"], "native:expiration_time", stats)
            else:
                _refresh_date(m, "resolve_at", k.get("expected_expiration_time"),
                              "native:expected_expiration_time", stats)
            stats["still_active"] += 1
        time.sleep(0.08)


def sweep_poly(markets, stats):
    by_cid = {m["platform_market_id"]: m for m in markets if m.get("platform_market_id")}
    cids = sorted(by_cid)
    for i in range(0, len(cids), 50):
        batch = cids[i:i + 50]
        rows = []
        failed = False
        for closed in (None, "true"):
            params = [("condition_ids", c) for c in batch] + [("limit", "100")]
            if closed:
                got = {r.get("conditionId") for r in rows}
                missing = [c for c in batch if c not in got]
                if not missing:
                    break
                params = [("condition_ids", c) for c in missing] + [("limit", "100"), ("closed", "true")]
            res = _get(GAMMA, params)
            if res in (None, "ERR"):
                stats["errors"] += 1
                failed = True
                continue
            rows += res
        seen = set()
        for row in rows:
            cid = row.get("conditionId")
            m = by_cid.get(cid)
            if not m or cid in seen:
                continue
            seen.add(cid)
            if row.get("closed"):
                final = (row.get("umaResolutionStatus") or "").lower() == "resolved"
                m["status"] = "resolved" if final else "closed"
                prices = row.get("outcomePrices")
                try:
                    p = json.loads(prices) if isinstance(prices, str) else prices
                    if final and p:
                        m["last_price"] = float(p[0])
                except (ValueError, TypeError):
                    pass
                ed = row.get("endDate")
                if ed:
                    m["resolve_at"] = ed
                ct = poly_closed_time(row)
                if ct:
                    m["settled_at"] = ct
                stats["resolved" if final else "closed"] += 1
            else:
                lp = row.get("lastTradePrice")
                if lp is not None:
                    m["last_price"] = float(lp)
                _refresh_date(m, "resolve_at", row.get("endDate"), "native:endDate", stats)
                stats["still_active"] += 1
        if failed:
            # A request in this batch failed — "absent from the response" is not "venue
            # confirmed gone". Leave the unseen markets untouched rather than closing
            # them off an HTTP error; the next sweep gets another look.
            stats["gone_left"] += len([c for c in batch if c not in seen])
            time.sleep(0.2)
            continue
        for cid in batch:
            if cid not in seen:
                m = by_cid[cid]
                if m.get("status") == "resolved":
                    stats["gone_left"] += 1   # keep the recorded settlement
                elif (m.get("close_at") or "9999")[:10] < TODAY:
                    m["status"] = "closed"
                    stats["gone_closed"] += 1
                else:
                    stats["gone_left"] += 1
        time.sleep(0.2)


from datetime import date
TODAY = date.today().isoformat()


def main():
    bundle = json.loads(BUNDLE.read_text())
    fresh_ids = {m["market_id"] for m in json.loads(FRESH.read_text())["markets"]}
    carried = [m for m in bundle["markets"] if m["market_id"] not in fresh_ids]
    kal = [m for m in carried if m.get("platform") == "kalshi"]
    pol = [m for m in carried if m.get("platform") == "polymarket"]
    print(f"carried markets: {len(carried)} (kalshi {len(kal)} / polymarket {len(pol)})")

    stats = {"resolved": 0, "closed": 0, "still_active": 0,
             "gone_closed": 0, "gone_left": 0, "errors": 0}
    sweep_kalshi(kal, stats)
    print(f"  kalshi done: {stats}")
    sweep_poly(pol, stats)
    print(f"  total: {stats}")

    if WRITE:
        BUNDLE.write_text(json.dumps(bundle, ensure_ascii=False, separators=(",", ":")))
        print(f"wrote {BUNDLE}")
    else:
        print("(dry run — no write; pass --write to apply)")


if __name__ == "__main__":
    main()
