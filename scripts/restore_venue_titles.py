#!/usr/bin/env python3
"""Restore each event's own venue title in the data file.

The enrichment step used to replace the venue's event title with a model's rewrite. The venue
titles are still on disk in the raw venue pulls, so they can be restored without any model call
and without a full refresh. For each event this script:

  question          <- the venue's title (from the newest raw pull that has the event)
  venue_category    <- Kalshi's own category label for the event (before ClearMarket's mapping)
  title_normalized  <- the earlier rewrite, kept for search (only when it differs)
  field_provenance.question.source <- "venue_title"

It changes nothing else: grades, sources, links and prices are untouched. Running it twice is safe.

  python3 scripts/restore_venue_titles.py web/data/universe-enriched-linked.json            # report only
  python3 scripts/restore_venue_titles.py web/data/universe-enriched-linked.json --write
"""
import glob
import json
import os
import sys
from pathlib import Path

RAW_ROOT = Path(os.environ.get("CM_RAW_ROOT") or Path.home() / "jeremy-os/raw")
FILES = (("kalshi-institutional.json", "kalshi"), ("poly-institutional.json", "polymarket"),
         ("poly-needs-classification.json", "polymarket"))


def venue_titles() -> dict:
    """(venue, slug) -> title, newest pull last so it wins."""
    out = {}
    for d in sorted(glob.glob(str(RAW_ROOT / "clearmarket-universe-2*"))):
        if d.endswith("_smoke"):
            continue
        for name, venue in FILES:
            p = Path(d) / name
            if not p.exists():
                continue
            try:
                j = json.loads(p.read_text())
            except Exception as e:
                print(f"  skipped unreadable {p}: {e}", file=sys.stderr)
                continue
            for ev in (j if isinstance(j, list) else (j.get("events") or j.get("data") or [])):
                if not isinstance(ev, dict):
                    continue
                slug = (ev.get("event_ticker") or "").lower() if venue == "kalshi" else (ev.get("slug") or "")
                title = (ev.get("title") or (ev.get("sub_title") if venue == "kalshi" else "") or "").strip()
                if slug and title:
                    out[(venue, slug)] = (title, ev.get("category") if venue == "kalshi" else None)
    return out


def restore(bundle: dict, titles: dict) -> dict:
    n = {"events": 0, "restored": 0, "already_venue_title": 0, "no_raw_title": 0}
    for e in bundle["events"]:
        n["events"] += 1
        t, venue_category = titles.get((e.get("venue"), e.get("slug"))) or (None, None)
        if not t:
            n["no_raw_title"] += 1
            continue
        if venue_category:
            e["venue_category"] = venue_category      # the venue's own label, before ClearMarket's mapping
        current = (e.get("question") or "").strip()
        if current != t:
            if current and not e.get("title_normalized"):
                e["title_normalized"] = current
            e["question"] = t
            n["restored"] += 1
        else:
            n["already_venue_title"] += 1
        e.setdefault("field_provenance", {})["question"] = {"source": "venue_title"}
    return n


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        raise SystemExit(__doc__)
    path = Path(args[0])
    titles = venue_titles()
    if len(titles) < 1000:
        raise SystemExit(f"only {len(titles)} venue titles found under {RAW_ROOT}; refusing to continue")
    bundle = json.loads(path.read_text())
    n = restore(bundle, titles)
    print(json.dumps(n))
    if n["no_raw_title"]:
        print(f"  {n['no_raw_title']} events keep their current title (no raw venue title on disk)")
    if "--write" in sys.argv:
        path.write_text(json.dumps(bundle, separators=(",", ":"), default=str))   # compact: the upload limit is 300 MiB
        print(f"wrote {path}")
    else:
        print("report only; pass --write to change the file")


if __name__ == "__main__":
    main()
