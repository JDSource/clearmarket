#!/usr/bin/env python3
"""One reading per Kalshi series for the CIRO 26-0215 screen.

Step 1 (coarse filter): a series goes forward only if Kalshi's event category or
its series category maps to a category the screen considers. Everything else is
not read.
Step 2 (reading): a language model reads the series title and one contract's
rules text once and answers: what kind of subject it is, who publishes the
number, which class that publisher is in, and whether the publisher is named in
the rules or inferred. The answer is stored per series and reused until the
rules text changes.
Step 3 (table): a fixed table turns the reading into a status and one reason.

Screening data supporting a dealer's own determination, not a compliance opinion.

Usage:
  python3 screen_series_read.py --series-file <kalshi series json> [--limit N] [--workers 6]
Writes web/data/series-readings-ciro-26-0215.json and a .tsv beside it.
"""
import argparse, hashlib, json, os, sys, time, collections
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).parent
BUNDLE = ROOT / "web/data/universe-enriched-linked.json"
OUT = ROOT / "web/data/series-readings-ciro-26-0215.json"
CACHE = ROOT / ".series-reading-cache"
OVERRIDES = ROOT / "screen_series_overrides.json"
MODEL = os.getenv("CM_SERIES_READ_MODEL", "claude-sonnet-5-6")
PROMPT_VERSION = "2"

KALSHI_CATEGORY_MAP = {
    "Economics": "economics", "Financials": "financials", "Commodities": "financials",
    "Companies": "companies", "Science and Technology": "technology", "Health": "health",
    "Climate and Weather": "climate", "Politics": "politics", "Elections": "politics",
    "Geopolitics": "geopolitics", "World": "geopolitics", "Crypto": "crypto",
    "Sports": "sports", "Entertainment": "entertainment", "Mentions": "mentions",
}
# Categories whose series are read. companies and crypto are read so the table,
# not the label, decides them.
READ_CATEGORIES = {"economics", "financials", "climate", "companies", "crypto"}

SUBJECT_TYPES = {
    "published_figure":       "An economic or financial statistic published on a schedule (inflation, jobs, GDP, housing or price index, national fuel price). Also a central bank's policy rate: its level after a meeting, the size or direction of the change at a meeting, and a count of rate cuts or hikes over a period.",
    "market_price":           "The market price or level of a commodity, currency, interest rate, bond yield, equity index or crypto asset at a stated time.",
    "weather_measurement":    "A measured weather, climate or other natural-environment quantity (temperature, rainfall, snowfall, storm count, hurricane category, earthquake magnitude, reservoir or lake level).",
    "single_company_figure":  "A number reported by or about one company (revenue, deliveries, subscribers, headcount, share price of one company).",
    "personal_figure":        "A number about one named person (net worth, pay, holdings).",
    "event_or_decision":      "Whether something happens or which choice is made: an announcement, product release, public offering, merger, appointment, closing, ban, a named scenario occurring. Includes 'will X happen before date'. Does not include a central bank's policy rate outcome.",
    "other":                  "None of the above.",
}
PUBLISHER_CLASSES = {
    "government_statistics_agency": "eligible",
    "central_bank": "eligible",
    "government_environmental_or_scientific_body": "eligible",
    "international_official_body": "eligible",
    "exchange_settlement_price": "eligible",
    "recognized_benchmark_or_index": "eligible",
    "market_price_feed": "eligible",
    "private_publisher": "eligible",
    "single_brand_vendor_index": "review",
    "company_filing": "review",
    "media": "review",
    "not_named": "review",
}
BASIS = {"named_in_rules", "inferred_from_subject", "from_kalshi_series_record", "not_established"}

SYSTEM = (
    "You classify prediction-market contract series for a data vendor. Read the series title and the "
    "rules text of one contract from the series. Answer only from that text. The 'Kalshi listed source' "
    "line is sometimes wrong for the series; trust the rules text over it. "
    "Reply with one JSON object and nothing else, with exactly these keys: "
    "subject_type, publisher, publisher_class, publisher_basis, why.\n"
    "subject_type, one of:\n" + "\n".join(f"- {k}: {v}" for k, v in SUBJECT_TYPES.items()) + "\n"
    "publisher: the organisation whose published number settles the contract, as a short name; empty string if none.\n"
    "publisher_class, one of: " + ", ".join(PUBLISHER_CLASSES) + ". "
    "government_statistics_agency covers national or state statistics and regulatory agencies (Bureau of Labor Statistics, "
    "Census Bureau, Energy Information Administration, Statistics Canada). recognized_benchmark_or_index covers an "
    "established index or benchmark with a named administrator (S&P, Case-Shiller, CF Benchmarks, ICE). market_price_feed "
    "covers aggregated price feeds (Pyth, a quoted spot price). private_publisher covers an established private "
    "organisation publishing a widely used series (American Automobile Association, Zillow, Freddie Mac, a university survey). "
    "single_brand_vendor_index covers a data vendor's own proprietary measure that is not widely used. company_filing "
    "means the number comes from the company's own reports. media means news reports decide it. not_named means the "
    "rules text does not name a publisher and none can be inferred.\n"
    "publisher_basis, one of: named_in_rules (the rules text names the publisher), inferred_from_subject (the rules do "
    "not name one but only one publisher is possible, such as a central bank for its own policy rate), from_kalshi_series_record (the rules text names no publisher and more than one is "
    "possible, but the Kalshi listed source names one that plausibly publishes this number; use it as the publisher and class it), "
    "not_established (none of these).\n"
    "why: one plain sentence, at most 25 words."
)


def status_for(r: dict, category: str) -> tuple[str, str]:
    """The fixed table. Returns (status, reason)."""
    st = r["subject_type"]
    if st == "event_or_decision":
        return "not_eligible", "not_a_published_figure"
    if st == "personal_figure":
        return "not_eligible", "personal_figure"
    if st == "other":
        return "review", "subject_not_classified"
    if st == "single_company_figure":
        return "review", "single_company_figure"
    if category == "crypto":
        return "review", "crypto_asset_price"
    cls = r["publisher_class"]
    if r["publisher_basis"] == "not_established":
        return "review", "publisher_not_named"
    if PUBLISHER_CLASSES[cls] == "eligible":
        return "eligible", "published_figure_with_publisher"
    return "review", {
        "single_brand_vendor_index": "publisher_single_brand_vendor",
        "company_filing": "publisher_company_filing",
        "media": "publisher_media",
        "not_named": "publisher_not_named",
    }[cls]


def parse(text: str):
    try:
        i = text.index("{")
        obj, _ = json.JSONDecoder().raw_decode(text[i:])
    except Exception:
        return None
    if set(obj) != {"subject_type", "publisher", "publisher_class", "publisher_basis", "why"}:
        return None
    if obj["subject_type"] not in SUBJECT_TYPES or obj["publisher_class"] not in PUBLISHER_CLASSES \
            or obj["publisher_basis"] not in BASIS:
        return None
    return obj


_client = None
usage = collections.Counter()


def read_series(item: dict) -> dict:
    global _client
    user = (
        f"Series title: {item['title']}\n"
        f"Example contract: {item['question']}\n"
        f"Kalshi listed source (may be wrong): {item['listed_source'] or 'none'}\n\n"
        f"Rules text:\n{item['rules'][:1800]}"
    )
    key = hashlib.sha256(f"{MODEL}|{PROMPT_VERSION}|{SYSTEM}|{user}".encode()).hexdigest()[:24]
    path = CACHE / f"{key}.json"
    if path.exists():
        obj = parse(path.read_text())
        if obj:
            usage["cache_hits"] += 1
            return obj
        path.unlink()
    if _client is None:
        import anthropic
        _client = anthropic.Anthropic()
    last = None
    for attempt in range(4):
        try:
            resp = _client.messages.create(
                model=MODEL, max_tokens=1500, system=SYSTEM,
                messages=[{"role": "user", "content": user}],
                extra_body={"output_config": {"effort": "low"}},
            )
        except Exception as e:  # rate limit or transient: back off and retry
            last = e
            time.sleep(2 ** attempt)
            continue
        usage["calls"] += 1
        usage["input_tokens"] += resp.usage.input_tokens
        usage["output_tokens"] += resp.usage.output_tokens
        text = "".join(b.text for b in resp.content if getattr(b, "type", "") == "text")
        obj = parse(text)
        if obj:
            CACHE.mkdir(exist_ok=True)
            path.write_text(json.dumps(obj))
            return obj
        last = ValueError(f"unusable reply: {text[:120]!r}")
    raise RuntimeError(f"{item['series']}: {last}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--series-file", required=True)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--reread", default="", help="file of series tickers to read again even if stored")
    ap.add_argument("--reread-all", action="store_true")
    a = ap.parse_args()

    series = {s["ticker"]: s for s in json.load(open(a.series_file))["series"]}
    b = json.load(open(BUNDLE))
    events = {e["event_id"]: e for e in b["events"]}
    groups = collections.defaultdict(list)
    for m in b["markets"]:
        if m["platform"] == "kalshi" and m["status"] == "open":
            groups[m["platform_market_id"].split("-")[0]].append(m)

    items, skipped = [], collections.Counter()
    for tick, ms in sorted(groups.items()):
        s = series.get(tick)
        ev = events.get(ms[0]["event_id"], {})
        ev_cat = ev.get("category")
        ser_raw = (s or {}).get("category")
        ser_cat = KALSHI_CATEGORY_MAP.get(ser_raw, ser_raw)
        if not ({ev_cat, ser_cat} & READ_CATEGORIES):
            skipped[ev_cat] += 1
            continue
        rep = max(ms, key=lambda m: len(m.get("resolution_rules_raw") or ""))
        srcs = (s or {}).get("settlement_sources") or []
        items.append({
            "series": tick, "title": (s or {}).get("title") or ev.get("question") or tick,
            "question": rep.get("question_raw") or ev.get("question") or "",
            "rules": rep.get("resolution_rules_raw") or rep.get("description_raw") or "",
            "listed_source": "; ".join(x.get("name") or "" for x in srcs[:4]),
            "event_category": ev_cat, "series_category_raw": ser_raw, "series_category": ser_cat,
            "open_contracts": len(ms),
            "example_ticker": rep["platform_market_id"],
        })
        items[-1]["rules_hash"] = hashlib.sha256((items[-1]["title"] + "|" + items[-1]["rules"][:1800]).encode()).hexdigest()[:16]
    if a.limit:
        items = items[:a.limit]
    print(f"series read: {len(items)}; series skipped by the coarse filter: {sum(skipped.values())} {dict(skipped)}", file=sys.stderr)

    stored = json.load(open(OUT))["series"] if OUT.exists() and not a.reread_all else {}
    force = set(open(a.reread).read().split()) if a.reread else set()
    changed = []
    failed = []
    def work(it):
        old = stored.get(it["series"])
        if old and it["series"] not in force and old.get("rules_hash") in (None, it["rules_hash"]):
            usage["stored"] += 1
            return it, {k: old[k] for k in ("subject_type", "publisher", "publisher_class", "publisher_basis", "why")} | {"_pv": old.get("prompt_version")}
        changed.append(it["series"])
        try:
            return it, read_series(it)
        except Exception as e:
            failed.append((it["series"], str(e)))
            return it, None
    out = {}
    overrides = json.load(open(OVERRIDES)) if OVERRIDES.exists() else {}
    with ThreadPoolExecutor(a.workers) as ex:
        for it, r in ex.map(work, items):
            if r is None:
                continue
            pv = r.pop("_pv", None) or PROMPT_VERSION
            cat = it["event_category"] if it["event_category"] in READ_CATEGORIES else it["series_category"]
            status, reason = status_for(r, "crypto" if "crypto" in (it["event_category"], it["series_category"]) else cat)
            ov = overrides.get(it["series"])
            decided = None
            if ov:
                status, reason = ov["status"], ov["reason"]
                decided = {"by": ov["decided_by"], "on": ov["decided_on"]}
            out[it["series"]] = {"decided": decided,
                                 **{k: it[k] for k in ("title", "event_category", "series_category_raw", "open_contracts", "example_ticker", "listed_source")},
                                 **r, "status": status, "reason": reason,
                                 "model": MODEL, "prompt_version": pv, "rules_hash": it["rules_hash"]}
    OUT.write_text(json.dumps({"_meta": {"regime": "ciro-26-0215", "model": MODEL, "prompt_version": PROMPT_VERSION,
                                          "series": len(out)}, "series": out}, indent=1))
    with open(OUT.with_suffix(".tsv"), "w") as f:
        cols = ["series", "status", "reason", "subject_type", "publisher", "publisher_class", "publisher_basis",
                "open_contracts", "event_category", "series_category_raw", "title", "listed_source", "why"]
        f.write("\t".join(cols) + "\n")
        for k, v in sorted(out.items(), key=lambda kv: (kv[1]["status"], kv[1]["reason"], -kv[1]["open_contracts"])):
            f.write("\t".join(str({**v, "series": k}.get(c, "")).replace("\t", " ") for c in cols) + "\n")
    OUT.with_name("series-readings-changed.txt").write_text("\n".join(sorted(changed)) + "\n")
    print(json.dumps({"usage": dict(usage), "read_now": len(changed), "failed": failed[:10], "failed_count": len(failed)}), file=sys.stderr)


if __name__ == "__main__":
    main()
