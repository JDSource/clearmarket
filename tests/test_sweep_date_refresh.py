#!/usr/bin/env python3
"""
The daily status sweep keeps a still-open market's dates in step with its venue.

Found 2027-01-02: Kalshi had moved the expected expiry of 146 open markets (for example
"US Nominal GDP in 2026?", from Dec 31, 2026 to Apr 1, 2027) and our copy still held the
first date, so they read as open but past their resolve date.

Run:  python3 -m pytest tests/test_sweep_date_refresh.py -v
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import settle_status_sweep as S


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch):
    monkeypatch.setattr(S.time, "sleep", lambda *_: None)


def new_stats():
    return {"resolved": 0, "closed": 0, "still_active": 0, "gone_closed": 0, "gone_left": 0, "errors": 0}


def kalshi_market(**over):
    m = {"platform": "kalshi", "platform_market_id": "KXGDPNOM-MEX26-1.7", "status": "open",
         "open_at": "2026-02-05T15:00:00Z", "close_at": "2027-04-01T15:00:00Z",
         "resolve_at": "2026-12-31T15:00:00Z", "field_provenance": {}}
    m.update(over)
    return m


def venue(monkeypatch, payload):
    monkeypatch.setattr(S, "_get", lambda url, params=None: payload)


def test_kalshi_active_market_takes_the_venues_later_expected_expiry(monkeypatch):
    venue(monkeypatch, {"market": {"status": "active", "close_time": "2027-04-01T15:00:00Z",
                                   "expected_expiration_time": "2027-04-01T15:00:00Z",
                                   "expiration_time": None, "last_price_dollars": "0.40"}})
    m, stats = kalshi_market(), new_stats()
    S.sweep_kalshi([m], stats)
    assert m["status"] == "open"
    assert m["resolve_at"] == "2027-04-01T15:00:00Z"
    assert m["close_at"] == "2027-04-01T15:00:00Z"          # unchanged: it already matched
    assert m["field_provenance"]["resolve_at"]["source"] == "native:expected_expiration_time"
    assert "close_at" not in m["field_provenance"]
    assert stats["still_active"] == 1 and stats["dates_refreshed"] == 1


def test_kalshi_contract_expiry_wins_over_the_estimate(monkeypatch):
    venue(monkeypatch, {"market": {"status": "active", "close_time": "2027-04-01T15:00:00Z",
                                   "expiration_time": "2027-04-08T15:00:00Z",
                                   "expected_expiration_time": "2027-04-01T15:00:00Z"}})
    m = kalshi_market()
    S.sweep_kalshi([m], new_stats())
    assert m["resolve_at"] == "2027-04-08T15:00:00Z"
    assert m["field_provenance"]["resolve_at"]["source"] == "native:expiration_time"


def test_missing_venue_dates_never_clear_ours(monkeypatch):
    venue(monkeypatch, {"market": {"status": "active"}})
    m, stats = kalshi_market(), new_stats()
    S.sweep_kalshi([m], stats)
    assert m["resolve_at"] == "2026-12-31T15:00:00Z" and m["close_at"] == "2027-04-01T15:00:00Z"
    assert "dates_refreshed" not in stats


def test_matching_dates_are_not_counted_as_a_refresh(monkeypatch):
    venue(monkeypatch, {"market": {"status": "active", "close_time": "2027-04-01T15:00:00Z",
                                   "expected_expiration_time": "2026-12-31T15:00:00Z"}})
    m, stats = kalshi_market(), new_stats()
    S.sweep_kalshi([m], stats)
    assert "dates_refreshed" not in stats and m["field_provenance"] == {}


def test_settled_kalshi_market_is_handled_as_before(monkeypatch):
    venue(monkeypatch, {"market": {"status": "finalized", "result": "yes", "close_time": "2027-01-01T04:59:59Z",
                                   "expected_expiration_time": "2027-06-01T00:00:00Z",
                                   "settlement_ts": "2027-01-01T15:32:33Z"}})
    m, stats = kalshi_market(), new_stats()
    S.sweep_kalshi([m], stats)
    assert m["status"] == "resolved" and m["last_price"] == 1.0
    assert m["resolve_at"] == "2027-01-01T04:59:59Z"          # the close time, not the estimate
    assert stats["resolved"] == 1 and "dates_refreshed" not in stats


def test_polymarket_active_market_takes_the_venues_end_date(monkeypatch):
    cid = "0xabc"
    venue(monkeypatch, [{"conditionId": cid, "closed": False, "endDate": "2027-01-05T00:00:00Z",
                         "lastTradePrice": 0.12}])
    m = {"platform": "polymarket", "platform_market_id": cid, "status": "open",
         "resolve_at": "2027-01-01T00:00:00Z", "field_provenance": {}}
    stats = new_stats()
    S.sweep_poly([m], stats)
    assert m["status"] == "open" and m["resolve_at"] == "2027-01-05T00:00:00Z"
    assert m["last_price"] == 0.12
    assert stats["still_active"] == 1 and stats["dates_refreshed"] == 1
