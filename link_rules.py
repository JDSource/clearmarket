#!/usr/bin/env python3
"""Rule pass over cross-venue links. No model. Run by merge_canon.py, or alone on a data file.

A question_id groups markets that a model judged to be about the same subject. That judgment is
loose: it has linked "3 rate hikes" to "3 rate cuts", and one bank's underwriting role to another's.
This pass makes the links honest in two ways.

1. Outcomes of one event are different outcomes. If two or more markets of the SAME event share a
   question_id, the identifier is removed from all of them.

2. Every remaining cross-venue link is a RELATED market. A link is additionally marked
   same_contract only when fixed rules hold for the pair:
     - the event category is in SAME_CONTRACT_CATEGORIES,
     - both markets state a numeric threshold and the thresholds are equal,
     - both state the same direction and the same settlement style,
     - their settlement dates are at most MAX_DATE_GAP_DAYS apart.
   The rules do not compare settlement sources. Crypto is left out for that reason: the two venues
   settle the same threshold against different price sources.

also_on entries become {venue, market_id, price, same_contract}. The Worker serves them as
related_markets and same_contract.

  python3 link_rules.py web/data/universe-enriched-linked.json            # report only
  python3 link_rules.py web/data/universe-enriched-linked.json --write
"""
import json
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

SAME_CONTRACT_CATEGORIES = {"economics", "financials"}
MAX_DATE_GAP_DAYS = 7


def _day(m):
    return (m.get("resolve_at") or m.get("close_at") or "")[:10]


def _gap(a, b):
    try:
        return abs((date.fromisoformat(_day(a)) - date.fromisoformat(_day(b))).days)
    except Exception:
        return None


def same_contract(a: dict, b: dict, category: str) -> bool:
    if category not in SAME_CONTRACT_CATEGORIES or a.get("platform") == b.get("platform"):
        return False
    if a.get("threshold") is None or a.get("threshold") != b.get("threshold"):
        return False
    if not a.get("direction") or a.get("direction") != b.get("direction"):
        return False
    if not a.get("settlement_style") or a.get("settlement_style") != b.get("settlement_style"):
        return False
    gap = _gap(a, b)
    return gap is not None and gap <= MAX_DATE_GAP_DAYS


def apply_link_rules(bundle: dict) -> dict:
    cat = {e["event_id"]: e.get("category") for e in bundle["events"]}
    n = Counter()

    groups = defaultdict(list)
    for m in bundle["markets"]:
        if m.get("question_id"):
            groups[m["question_id"]].append(m)

    # 1. outcomes of one event never share an identifier
    for qid, group in groups.items():
        per_event = Counter(m["event_id"] for m in group)
        for m in group:
            if per_event[m["event_id"]] > 1:
                m["question_id_removed"] = qid          # audit trail; not served
                m["question_id"] = None
                m["match_confidence"] = None
                n["identifiers_removed_from_sibling_outcomes"] += 1

    # 2. rebuild links from what is left
    groups = defaultdict(list)
    for m in bundle["markets"]:
        m["also_on"] = None
        if m.get("question_id"):
            groups[m["question_id"]].append(m)
    for group in groups.values():
        for m in group:
            links = []
            for o in group:
                if o["platform"] == m["platform"]:
                    continue
                same = same_contract(m, o, cat.get(m["event_id"]))
                links.append({"venue": o["platform"], "market_id": o["market_id"],
                              "price": o.get("last_price"), "same_contract": same})
                n["same_contract_links" if same else "related_only_links"] += 1
            if links:
                m["also_on"] = links
                n["markets_with_links"] += 1
    return dict(n)


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        raise SystemExit(__doc__)
    path = Path(args[0])
    bundle = json.loads(path.read_text())
    print(json.dumps(apply_link_rules(bundle)))
    if "--write" in sys.argv:
        path.write_text(json.dumps(bundle, separators=(",", ":"), default=str))   # compact: the upload limit is 300 MiB
        print(f"wrote {path}")
    else:
        print("report only; pass --write to change the file")


if __name__ == "__main__":
    main()
