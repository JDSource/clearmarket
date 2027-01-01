"""Rules for cross-venue links and for restoring venue titles. No network, no model."""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from link_rules import apply_link_rules, same_contract  # noqa: E402

spec = importlib.util.spec_from_file_location("restore_venue_titles", ROOT / "scripts/restore_venue_titles.py")
rvt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rvt)


def mk(mid, ev, platform, qid, **kw):
    return {"market_id": mid, "event_id": ev, "platform": platform, "question_id": qid, "last_price": 0.5,
            "threshold": kw.get("threshold"), "direction": kw.get("direction"),
            "settlement_style": kw.get("style"), "resolve_at": kw.get("date", "2027-12-31T00:00:00Z")}


def test_outcomes_of_one_event_never_share_an_identifier():
    b = {"events": [{"event_id": "E1", "category": "economics"}, {"event_id": "E2", "category": "economics"}],
         "markets": [mk("cut", "E1", "kalshi", "Q1"), mk("hike", "E1", "kalshi", "Q1"), mk("p", "E2", "polymarket", "Q1")]}
    n = apply_link_rules(b)
    by = {m["market_id"]: m for m in b["markets"]}
    assert by["cut"]["question_id"] is None and by["hike"]["question_id"] is None
    assert by["cut"]["question_id_removed"] == "Q1"
    assert by["p"]["question_id"] == "Q1" and by["p"]["also_on"] is None   # nothing left to link to
    assert n["identifiers_removed_from_sibling_outcomes"] == 2


def test_related_by_default_same_contract_only_when_rules_hold():
    k = mk("k", "E1", "kalshi", "Q", threshold=3.0, direction="above", style="terminal")
    p = mk("p", "E2", "polymarket", "Q", threshold=3.0, direction="above", style="terminal", date="2028-01-03T00:00:00Z")
    b = {"events": [{"event_id": "E1", "category": "economics"}, {"event_id": "E2", "category": "economics"}], "markets": [k, p]}
    apply_link_rules(b)
    assert k["also_on"] == [{"venue": "polymarket", "market_id": "p", "price": 0.5, "same_contract": True}]
    assert not same_contract(k, {**p, "threshold": 3.5}, "economics")          # different threshold
    assert not same_contract(k, {**p, "direction": "below"}, "economics")      # cut versus hike
    assert not same_contract(k, {**p, "resolve_at": "2028-03-01T00:00:00Z"}, "economics")
    assert not same_contract(k, p, "crypto")                                    # settlement sources differ
    assert not same_contract({**k, "threshold": None}, {**p, "threshold": None}, "economics")


def test_restore_keeps_the_rewrite_for_search_and_is_repeatable():
    b = {"events": [{"venue": "kalshi", "slug": "kxfed-27jan", "question": "Will the Fed make a decision?", "category": "economics"}]}
    titles = {("kalshi", "kxfed-27jan"): ("Fed decision in January?", "Economics")}
    assert rvt.restore(b, titles)["restored"] == 1
    e = b["events"][0]
    assert e["question"] == "Fed decision in January?"
    assert e["title_normalized"] == "Will the Fed make a decision?"
    assert e["venue_category"] == "Economics"
    assert e["field_provenance"]["question"]["source"] == "venue_title"
    again = rvt.restore(b, titles)
    assert again["restored"] == 0 and e["title_normalized"] == "Will the Fed make a decision?"
