#!/usr/bin/env python3
"""
ClearMarket Enhancement Script — v0.1.0

Transforms raw Kalshi + Polymarket API JSON into the ClearMarket 4-table
specimen shape (events / markets / marks / resolution_log), matching the
JSON Schema contracts in outputs/clearmarket/schema/.

Input:  ~/jeremy-os/raw/clearmarket-api-pulls-apr22/
Output: ~/jeremy-os/outputs/clearmarket/samples/<specimen>/specimen.json

Run:    python3 enhance.py
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests
from dotenv import load_dotenv

# Load .env from the script's directory
SCRIPT_DIR = Path(__file__).parent
load_dotenv(dotenv_path=SCRIPT_DIR / ".env")

# -----------------------------------------------------------------
# Paths
# -----------------------------------------------------------------
RAW_DIR     = Path.home() / "jeremy-os/raw/clearmarket-api-pulls-apr22"
OUTPUT_DIR  = Path.home() / "jeremy-os/outputs/clearmarket/samples"
CACHE_DIR   = SCRIPT_DIR / ".enhance-cache"
LLM_CACHE   = CACHE_DIR / "llm"
CLOB_CACHE  = CACHE_DIR / "clob"
RUN_AT      = datetime.now(timezone.utc).isoformat()
SNAPSHOT_DATE_STR = "2026-04-22"  # raw pulls were on Apr 22

# -----------------------------------------------------------------
# LLM client (Anthropic Haiku 4.5) with file-based cache
# -----------------------------------------------------------------
_llm_client = None
# Stats tracked per-model for accurate cost reporting
_llm_stats  = {}  # model -> {"calls", "cache_hits", "input_tokens", "output_tokens"}
LLM_MODEL_HAIKU  = "claude-haiku-4-5-20251001"  # fast + cheap, for mechanical fields
LLM_MODEL_SONNET = "claude-sonnet-4-6"          # better constraint-following, for editorial_notes


def _get_llm_client():
    global _llm_client
    if _llm_client is None:
        from anthropic import Anthropic
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise RuntimeError("ANTHROPIC_API_KEY not set; load from .env or export it")
        _llm_client = Anthropic(api_key=api_key)
    return _llm_client


def _stats(model: str) -> dict:
    if model not in _llm_stats:
        _llm_stats[model] = {"calls": 0, "cache_hits": 0, "input_tokens": 0, "output_tokens": 0}
    return _llm_stats[model]


def _log_llm_usage() -> None:
    """Append this process's paid-call totals to CM_LLM_USAGE_LOG (one JSON line), so the
    steps that do not print a cost summary (unify, link, canon) are still measured."""
    path = os.getenv("CM_LLM_USAGE_LOG")
    if not path or not any(s["calls"] for s in _llm_stats.values()):
        return
    import json as _json, sys as _sys
    with open(path, "a") as f:
        f.write(_json.dumps({"argv": _sys.argv, "stats": _llm_stats}) + "\n")


import atexit as _atexit
_atexit.register(_log_llm_usage)


# Prompt text that was corrected after outputs were cached under the old wording. A cache miss
# under the new text falls back to the entry stored under the old text, so correcting a prompt
# does not force every already-enriched event to be paid for again. New events use the new text.
_LEGACY_PROMPT_TEXT = [
    ('When referring to market dates, use the year stated in the provided question or description; never substitute a different year. ',
     "Today's date is April 23, 2026. When referring to market dates, use the year from the provided question or description; do not drift to earlier years. "),
    ("Year tags must use the market's actual resolution year, as given in the prompt. ",
     "Today's date is April 23, 2026. Year tags should reflect the market's actual resolution year, not an earlier year. "),
]


def _json_object_ok(text: str) -> bool:
    """A response that should contain a JSON object does."""
    import json as _j, re as _r
    m = _r.search(r"\{.*\}", text or "", _r.S)
    if not m:
        return False
    try:
        return isinstance(_j.loads(m.group(0)), dict)
    except Exception:
        return False


def llm_call(prompt: str, system: str = "", max_tokens: int = 300,
             model: str = LLM_MODEL_HAIKU, validate=None) -> str:
    """Cached Anthropic call. Returns generated text. Model selectable per-call.
    validate: optional callable(text) -> bool. A response that fails validation is
    never written to the cache, and a cached response that fails it is evicted and
    refetched once — otherwise one truncated/malformed output poisons every retry."""
    cache_key = hashlib.sha256(
        f"{model}|{max_tokens}|{system}|{prompt}".encode()
    ).hexdigest()[:24]
    cache_path = LLM_CACHE / f"{cache_key}.txt"
    if validate is None:
        validate = lambda t: bool((t or "").strip())   # never store or reuse an empty response
    if not cache_path.exists():
        for new_text, old_text in _LEGACY_PROMPT_TEXT:
            if new_text in system:
                legacy = hashlib.sha256(
                    f"{model}|{max_tokens}|{system.replace(new_text, old_text)}|{prompt}".encode()
                ).hexdigest()[:24]
                legacy_path = LLM_CACHE / f"{legacy}.txt"
                if legacy_path.exists():
                    cache_path = legacy_path
                    break
    if cache_path.exists():
        cached = cache_path.read_text().strip()
        if validate is None or validate(cached):
            _stats(model)["cache_hits"] += 1
            return cached
        cache_path.unlink()  # poisoned entry — evict and refetch

    client = _get_llm_client()
    msg_kwargs = {
        "model":      model,
        "max_tokens": max_tokens,
        "messages":   [{"role": "user", "content": prompt}],
    }
    if system:
        msg_kwargs["system"] = system
    import time
    for _attempt in range(4):
        try:
            resp = client.messages.create(**msg_kwargs)
            break
        except Exception:
            if _attempt == 3:
                raise
            time.sleep(2 ** _attempt)   # 1s, 2s, 4s backoff — absorbs concurrency rate-limits
    text = resp.content[0].text.strip()

    s = _stats(model)
    s["calls"] += 1
    s["input_tokens"]  += resp.usage.input_tokens
    s["output_tokens"] += resp.usage.output_tokens

    if validate is None or validate(text):
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_text(text)
    return text


# -----------------------------------------------------------------
# Polymarket CLOB order book fetcher with file cache
# -----------------------------------------------------------------
_clob_stats = {"fetches": 0, "cache_hits": 0, "failures": 0}
CLOB_BASE   = "https://clob.polymarket.com"


def fetch_clob_orderbook(token_id: str) -> dict:
    """GET /book?token_id=X. Returns {bids: [{price, size}, ...], asks: [...]}.
    Cached to disk; subsequent runs are offline.
    """
    cache_path = CLOB_CACHE / f"{token_id}.json"
    if cache_path.exists():
        _clob_stats["cache_hits"] += 1
        return json.loads(cache_path.read_text())
    try:
        r = requests.get(f"{CLOB_BASE}/book", params={"token_id": token_id}, timeout=10)
        r.raise_for_status()
        data = r.json()
    except Exception as e:
        _clob_stats["failures"] += 1
        print(f"  [clob] fetch failed for {token_id[:12]}...: {e}", file=sys.stderr)
        return {"bids": [], "asks": []}
    _clob_stats["fetches"] += 1
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps(data))
    return data


def _best_price(book_side: list, side: str) -> tuple:
    """Return (best_price, best_size_in_usd) or (None, None). side = 'bid' or 'ask'."""
    if not book_side:
        return (None, None)
    entries = [(float(e["price"]), float(e["size"])) for e in book_side
               if e.get("price") is not None and e.get("size") is not None]
    if not entries:
        return (None, None)
    best = max(entries, key=lambda x: x[0]) if side == "bid" else min(entries, key=lambda x: x[0])
    price, size_shares = best
    # Poly CLOB size is in shares. USD notional = shares * price.
    size_usd = round(size_shares * price, 2)
    return (price, size_usd)

# -----------------------------------------------------------------
# Specimen configs — one per shipping specimen
# -----------------------------------------------------------------
SPECIMENS = [
    {
        "id":       "iran",
        "sources":  ["poly-iran.json"],
        "pattern":  "poly_per_market_event",    # each child market = distinct canonical question
        "category": "geopolitics",
        "tags":     ["iran-conflict", "uma-subjective"],
        "res_source_type_default": "subjective",
        "editorial_autofill": {
            "poly_underlying_reference":    "No single structured data feed — resolution by consensus of credible news reporting (UMA Optimistic Oracle, subjective mechanism).",
            "poly_resolution_source":  "Credible news reporting (subjective — no specific feed cited in market description).",
            "editorial_notes":              "One of 9 sub-questions in the iran-conflict family. Polymarket lists as distinct deadline/scenario variants; all resolve via UMA optimistic oracle with subjective 'consensus of credible reporting' language. No named data source. Dispute risk is non-trivial given the interpretive latitude on what counts as 'qualifying military action' and 'consensus.' Pull the full family with /events?tag=iran-conflict.",
        },
    },
    {
        "id":       "fed-apr-2026",
        "sources":  ["poly-event-fed.json", "kalshi-fed-apr-markets.json", "kalshi-fed-series.json"],
        "pattern":  "shared_event_cross_platform",  # all markets slice ONE canonical question
        "category": "macro",
        "tags":     ["fed-rate-decisions", "fomc", "cross-platform", "macro"],
        "res_source_type_default": "central_bank",
        "kalshi_event_ticker":     "KXFED-26APR",  # filter Kalshi raw to just this series
        "canonical_question": "What will the Federal Reserve announce at the April 2026 FOMC meeting?",
        "canonical_slug": "fed-april-2026-rate-decision",
        "editorial_autofill": {
            "poly_underlying_reference":    "Federal Reserve FOMC statement (federalreserve.gov/monetarypolicy). Named in Polymarket description prose; mechanism is UMA optimistic oracle.",
            "poly_resolution_source":  "Federal Reserve (per market description; UMA arbitrates).",
            "poly_res_source_type_override":"central_bank",  # Fed Poly markets cite federalreserve.gov — NOT subjective
            "kalshi_underlying_reference":  "Upper bound of federal funds target rate per Federal Reserve Board of Governors (federalreserve.gov/monetarypolicy/fomccalendars.htm). Settled by Kalshi staff from Fed statement.",
            "editorial_notes":              "Cross-platform single event. 4 Polymarket directional markets (YES/NO on Fed actions) resolve via UMA optimistic oracle; 11 Kalshi strike markets (KXFED-26APR series) resolve via Kalshi staff against Federal Reserve Board of Governors releases. Both platforms point to the same real-world data source (Fed FOMC statement), but mechanism + arbiter differ. Primary market is a Kalshi strike for source clarity. Institutional buyers comparing across venues see uniform underlying + divergent mechanism — the canonical cross-venue normalization use case.",
        },
    },
    {
        "id":       "netanyahu",
        "sources":  ["poly-bibi.json"],
        "pattern":  "poly_per_market_event",
        "category": "geopolitics",
        "tags":     ["netanyahu", "israel", "uma-subjective"],
        "res_source_type_default": "subjective",
        "editorial_autofill": {
            "poly_underlying_reference":    "No single structured data feed — resolution by consensus of credible news reporting (UMA Optimistic Oracle, subjective mechanism).",
            "poly_resolution_source":  "Credible news reporting (subjective — no specific feed cited in market description).",
            "editorial_notes":              "One of 4 sub-questions in the netanyahu family. Polymarket lists as deadline variants on Netanyahu's tenure as Israeli PM; all resolve via UMA optimistic oracle with subjective source language. No named data feed. Dispute risk concentrated in resolution-timing edge cases (caretaker PM, coalition collapse, etc.). Pull the full family with /events?tag=netanyahu.",
        },
    },
    {
        "id":       "sp500-2026",
        "sources":  ["kalshi-inxy-markets.json", "kalshi-inxy-series.json"],
        "pattern":  "kalshi_shared_event",          # 30 strikes slice ONE canonical question
        "category": "macro",
        "tags":     ["sp500", "equities", "yearly", "strike-ladder"],
        "res_source_type_default": "regulated_data_vendor",
        "kalshi_event_ticker":     "KXINXY-26DEC31H1600",  # filter out legacy 2025 series contamination
        "canonical_question": "Where will the S&P 500 close on December 31, 2026?",
        "canonical_slug": "sp-500-close-end-of-2026",
        "editorial_autofill": {
            "kalshi_underlying_reference":  "S&P 500 index closing value on December 31, 2026, per S&P Dow Jones Indices (editorial clarification — Kalshi series metadata references 'for example, Google Finance' loosely; the authoritative index calculator is SPDJI).",
            "editorial_notes":              "Single event, 30-market strike ladder (Kalshi KXINXY-26DEC31H1600). Each binary strike resolves on the S&P 500 closing value at year-end 2026. Kalshi series settlement source is named loosely ('for example, Google Finance'); ClearMarket classifies as regulated_data_vendor because the authoritative index is calculated by S&P Dow Jones Indices. Primary market is a mid-ladder strike. This specimen demonstrates editorial refinement on top of weak platform source-naming — the Markit move.",
        },
    },
]

# -----------------------------------------------------------------
# Canonical ID generation — deterministic from slug
# Format: CM + 9 vowel-free base36 + 1 mod-10 check = 12 chars
# -----------------------------------------------------------------
VOWEL_FREE_ALPHABET = "0123456789BCDFGHJKLMNPQRSTVWXYZ"  # 31 chars


def _cm_id(prefix: str, seed: str) -> str:
    """Deterministic 12-char id: prefix + 9 vowel-free base31 chars + 1 mod-10 check.
    Same body algorithm for events and markets; only the prefix differs."""
    h = hashlib.blake2s(seed.encode(), digest_size=16).hexdigest()
    num = int(h, 16)
    body = ""
    for _ in range(9):
        body = VOWEL_FREE_ALPHABET[num % len(VOWEL_FREE_ALPHABET)] + body
        num //= len(VOWEL_FREE_ALPHABET)
    check_val = sum(VOWEL_FREE_ALPHABET.index(c) for c in body) % 10
    return f"{prefix}{body}{check_val}"


def generate_event_id(seed: str) -> str:
    return _cm_id("CM-EVT-", seed)


def generate_market_id(seed: str) -> str:
    """Deterministic market id, hashed from venue + venue-native market id
    (Kalshi ticker / Polymarket conditionId). Stable across re-enrichment so
    marks history, cross-venue links, and catalysts survive a re-run -- the
    CUSIP-model 'assigned + pinned' property a reference layer needs.
    Replaces the old session counter (next_market_id), kept for the specimens."""
    return _cm_id("CM-MKT-", seed)


def load_json(filename: str):
    return json.loads((RAW_DIR / filename).read_text())


# Global market_id counter (BIGSERIAL analog)
_market_id_counter = 1000


def next_market_id() -> str:
    global _market_id_counter
    mid = _market_id_counter
    _market_id_counter += 1
    return f"CM-MKT-{mid:06d}"


# -----------------------------------------------------------------
# Enhancement helpers — CM structures
# -----------------------------------------------------------------

EDITORIAL_STUB = "TO_BE_FILLED_BY_EDITOR"


def empty_field_provenance(stored_fields: dict, api_fields: set, editorial_fields: set) -> dict:
    """Flag each populated field with its source."""
    fp = {}
    for field, value in stored_fields.items():
        if value in (None, [], {}, EDITORIAL_STUB):
            continue
        if field in api_fields:
            fp[field] = {"source": "platform_api"}
        elif field in editorial_fields:
            fp[field] = {"source": "clearmarket_editorial"}
    return fp


def build_event(event_id: str, slug: str, question: str, category: str,
                tags: list, primary_market_id, catalyst_dates: list,
                editorial_notes, question_source: str = "clearmarket_editorial") -> dict:
    """Build an events-table row (stored shape, no derived fields)."""
    ev = {
        "event_id":              event_id,
        "slug":                  slug,
        "question":              question,
        "category":              category,
        "tags":                  tags,
        "primary_market_id":     primary_market_id,
        "primary_market_locked": False,
        "catalyst_dates":        catalyst_dates,
        "published":             True,
        "editorial_notes":       editorial_notes,
        "created_at":            RUN_AT,
        "updated_at":            RUN_AT,
    }
    # Provenance
    ev["field_provenance"] = {
        "slug":            {"source": "platform_api"},
        "question":        {"source": question_source},
        "category":        {"source": "clearmarket_editorial"},
        "tags":            {"source": "clearmarket_editorial"},
    }
    if editorial_notes:
        ev["field_provenance"]["editorial_notes"] = {"source": "clearmarket_editorial"}
    return ev


def poly_market_to_cm(poly_market: dict, event_id: str, res_source_type_default: str,
                      autofill: dict = None) -> dict:
    """Transform one Polymarket child market → CM markets row.

    `autofill` (per-specimen editorial defaults) can supply:
      - poly_underlying_reference       → str
      - poly_resolution_source     → str (used only when Poly ships empty)
      - poly_res_source_type_override   → str (overrides res_source_type_default)
    """
    autofill = autofill or {}
    res_source_type = autofill.get("poly_res_source_type_override") or res_source_type_default

    desc = poly_market.get("description") or ""
    poly_resolution_source = poly_market.get("resolutionSource") or None
    # Polymarket uma_resolution_status tells us the resolution state
    status = "open" if poly_market.get("active") and not poly_market.get("closed") else (
        "resolved" if poly_market.get("automaticallyResolved") or poly_market.get("umaResolutionStatus") == "resolved"
        else "closed"
    )

    # Resolved timestamp — use Poly's closedTime when the market actually resolved;
    # falls back to scheduled umaEndDate only if closedTime is absent.
    if status == "resolved":
        resolved_at = poly_market.get("closedTime") or poly_market.get("umaEndDate") or poly_market.get("endDate")
    else:
        resolved_at = None

    # settled_at: the venue settlement timestamp ONLY (never a deadline fallback) — the field
    # build_resolution_log.py reads. Stamping it at ingest keeps union_vintages' "fresh wins"
    # from regressing resolution dates to deadlines on re-enrich (2026-07-24 swarm finding).
    settled_at = None
    if status in ("resolved", "closed") and poly_market.get("closedTime"):
        ct = str(poly_market["closedTime"]).strip().replace(" ", "T")
        settled_at = ct[:-3] + "Z" if ct.endswith("+00") else ct

    # underlying_reference: autofill wins if provided, else stub
    underlying_ref = autofill.get("poly_underlying_reference", EDITORIAL_STUB)

    # resolution_source: platform-shipped wins, else autofill, else stub
    if poly_resolution_source:
        resolution_source = poly_resolution_source
        resolution_source_src = "platform_api"
    elif "poly_resolution_source" in autofill:
        resolution_source = autofill["poly_resolution_source"]
        resolution_source_src = "clearmarket_editorial"
    else:
        resolution_source = EDITORIAL_STUB
        resolution_source_src = None

    m = {
        "market_id":                next_market_id(),
        "platform":                 "polymarket",
        "platform_market_id":       poly_market["conditionId"],
        "event_id":                 event_id,
        "platform_event_id":        None,  # Poly ships flat; parent event slug lives separately
        "question_raw":             poly_market.get("question"),
        "description_raw":          desc,
        "category_raw":             None,
        "contract_type":            "binary",
        "settlement_currency":      "USDC",
        "tick_size":                float(poly_market["orderPriceMinTickSize"]) if poly_market.get("orderPriceMinTickSize") else None,
        "contract_multiplier":      1.0,
        "underlying_reference":     underlying_ref,
        "close_at":                 poly_market.get("endDate"),
        "last_trading_date":        poly_market.get("endDate"),
        "resolve_at":               poly_market.get("umaEndDate") or poly_market.get("endDate"),
        "status":                   status,
        "resolution_rules_raw":     desc,  # Poly ships rules inline in description
        "resolution_triggers":      None,  # editor parses from description
        "arbitration_model":     "uma_oracle",
        "resolution_proposer":           "managed_whitelist",  # MOOV2 default Aug 2025+
        "resolution_source":   resolution_source,
        "source_citation":    None,
        "source_type":   res_source_type,
        "contract_terms_url":       None,
        "resolution_outcome":       None,
        "resolution_value":         None,
        "resolved_at":              resolved_at,
        "settled_at":               settled_at,
        "first_seen_at":            RUN_AT,
        "last_updated_at":          RUN_AT,
    }
    m["field_provenance"] = {
        "platform":                {"source": "platform_api"},
        "platform_market_id":      {"source": "platform_api"},
        "question_raw":            {"source": "platform_api"},
        "description_raw":         {"source": "platform_api"},
        "contract_type":           {"source": "platform_api"},
        "settlement_currency":     {"source": "platform_api"},
        "tick_size":               {"source": "platform_api"},
        "close_at":                {"source": "platform_api"},
        "resolve_at":              {"source": "platform_api"},
        "status":                  {"source": "platform_api"},
        "resolution_rules_raw":    {"source": "platform_api"},
        "arbitration_model":    {"source": "clearmarket_editorial"},
        "resolution_proposer":          {"source": "clearmarket_editorial"},
        "source_type":  {"source": "clearmarket_editorial"},
        "event_id":                {"source": "clearmarket_editorial"},
    }
    if resolved_at:
        m["field_provenance"]["resolved_at"] = {"source": "platform_api"}
    if underlying_ref != EDITORIAL_STUB:
        m["field_provenance"]["underlying_reference"] = {"source": "clearmarket_editorial"}
    if resolution_source_src:
        m["field_provenance"]["resolution_source"] = {"source": resolution_source_src}
    return m


def kalshi_market_to_cm(kalshi_market: dict, event_id: str, series_meta: dict,
                        res_source_type: str, autofill: dict = None) -> dict:
    """Transform one Kalshi market → CM markets row.

    `autofill` can supply:
      - kalshi_underlying_reference → str

    Kalshi NEVER falls back to UMA-style subjective defaults. If series metadata
    lacks settlement_sources, resolution_source stays as EDITORIAL_STUB for
    human review — do not paper over with Poly-style phrasing.
    """
    autofill = autofill or {}

    # settlement_sources from the series — authoritative for Kalshi
    settlement_sources = series_meta.get("settlement_sources") or []
    source_name = settlement_sources[0]["name"] if settlement_sources else None
    source_url  = settlement_sources[0]["url"]  if settlement_sources else None

    # underlying_reference: autofill wins if provided, else stub
    underlying_ref = autofill.get("kalshi_underlying_reference", EDITORIAL_STUB)

    # status mapping
    status_raw = kalshi_market.get("status", "")
    status = {
        "active":   "open",
        "open":     "open",
        "closed":   "closed",
        "settled":  "resolved",
        "resolved": "resolved",
        "finalized":"resolved",
    }.get(status_raw, "open")

    # Kalshi ships rules split across rules_primary + rules_secondary
    rules_combined = "\n\n".join(filter(None, [
        kalshi_market.get("rules_primary"),
        kalshi_market.get("rules_secondary"),
    ]))

    m = {
        "market_id":                next_market_id(),
        "platform":                 "kalshi",
        "platform_market_id":       kalshi_market["ticker"],
        "event_id":                 event_id,
        "platform_event_id":        kalshi_market.get("event_ticker"),
        "question_raw":             kalshi_market.get("title"),
        "description_raw":          kalshi_market.get("subtitle") or kalshi_market.get("yes_sub_title"),
        "category_raw":             series_meta.get("category"),
        "contract_type":            "binary",
        "settlement_currency":      "USD",
        "tick_size":                0.01,  # Kalshi standard cent-tick
        "contract_multiplier":      float(kalshi_market.get("notional_value_dollars", 1.0)) if kalshi_market.get("notional_value_dollars") else 1.0,
        "underlying_reference":     underlying_ref,
        "close_at":                 kalshi_market.get("close_time"),
        "last_trading_date":        kalshi_market.get("close_time"),
        "resolve_at":               kalshi_market.get("expected_expiration_time") or kalshi_market.get("expiration_time"),
        "status":                   status,
        "resolution_rules_raw":     rules_combined or None,
        "resolution_triggers":      None,
        "arbitration_model":     "kalshi_staff",
        "resolution_proposer":           "platform_staff",
        "resolution_source":   source_name or EDITORIAL_STUB,
        "source_citation":    source_url,
        "source_type":   res_source_type,
        "contract_terms_url":       series_meta.get("contract_terms_url"),
        "resolution_outcome":       kalshi_market.get("result") or None,
        "resolution_value":         float(kalshi_market["expiration_value"]) if kalshi_market.get("expiration_value") not in (None, "") else None,
        "resolved_at":              kalshi_market.get("expiration_time") if status == "resolved" else None,
        "settled_at":               (kalshi_market.get("settlement_ts") or kalshi_market.get("close_time")) if status == "resolved" else None,
        "first_seen_at":            RUN_AT,
        "last_updated_at":          RUN_AT,
    }
    m["field_provenance"] = {
        "platform":                {"source": "platform_api"},
        "platform_market_id":      {"source": "platform_api"},
        "platform_event_id":       {"source": "platform_api"},
        "question_raw":            {"source": "platform_api"},
        "description_raw":         {"source": "platform_api"},
        "category_raw":            {"source": "platform_api"},
        "contract_type":           {"source": "platform_api"},
        "settlement_currency":     {"source": "platform_api"},
        "tick_size":               {"source": "platform_api"},
        "contract_multiplier":     {"source": "platform_api"},
        "close_at":                {"source": "platform_api"},
        "resolve_at":              {"source": "platform_api"},
        "status":                  {"source": "platform_api"},
        "resolution_rules_raw":    {"source": "platform_api"},
        "contract_terms_url":      {"source": "platform_api"},
        "arbitration_model":    {"source": "clearmarket_editorial"},
        "resolution_proposer":          {"source": "clearmarket_editorial"},
        "source_type":  {"source": "clearmarket_editorial"},
        "event_id":                {"source": "clearmarket_editorial"},
    }
    if source_name:
        m["field_provenance"]["resolution_source"] = {"source": "platform_api"}
        m["field_provenance"]["source_citation"]  = {"source": "platform_api"}
    if underlying_ref != EDITORIAL_STUB:
        m["field_provenance"]["underlying_reference"] = {"source": "clearmarket_editorial"}
    return m


def poly_mark_from_market(cm_market: dict, poly_market: dict) -> dict:
    """Build a marks row from a Polymarket market payload.

    v0.1: fetches full 4-side order book from Poly CLOB API per market.
    clobTokenIds is a 2-element JSON array [YES_token, NO_token].
    """
    # Fallback values from the Gamma event payload
    last_px       = _to_float(poly_market.get("lastTradePrice"))
    gamma_best_ask = _to_float(poly_market.get("bestAsk"))
    gamma_spread   = _to_float(poly_market.get("spread"))
    gamma_yes_bid  = (gamma_best_ask - gamma_spread) if (gamma_best_ask is not None and gamma_spread is not None) else None

    # CLOB: parse clobTokenIds (Poly ships as JSON string)
    token_ids_raw = poly_market.get("clobTokenIds")
    if isinstance(token_ids_raw, str):
        try:
            token_ids = json.loads(token_ids_raw)
        except json.JSONDecodeError:
            token_ids = []
    else:
        token_ids = token_ids_raw or []

    yes_bid = yes_ask = no_bid = no_ask = None
    yes_bid_size = yes_ask_size = no_bid_size = no_ask_size = None

    if len(token_ids) >= 2:
        yes_book = fetch_clob_orderbook(token_ids[0])
        no_book  = fetch_clob_orderbook(token_ids[1])
        yes_bid, yes_bid_size = _best_price(yes_book.get("bids", []), "bid")
        yes_ask, yes_ask_size = _best_price(yes_book.get("asks", []), "ask")
        no_bid,  no_bid_size  = _best_price(no_book.get("bids", []),  "bid")
        no_ask,  no_ask_size  = _best_price(no_book.get("asks", []),  "ask")

    # Fall back to Gamma-derived yes_bid/yes_ask if CLOB was unavailable
    if yes_bid is None:
        yes_bid = gamma_yes_bid
    if yes_ask is None:
        yes_ask = gamma_best_ask

    return _build_mark(
        market_id=cm_market["market_id"],
        yes_bid=yes_bid, yes_ask=yes_ask,
        no_bid=no_bid,   no_ask=no_ask,
        yes_bid_size_usd=yes_bid_size, yes_ask_size_usd=yes_ask_size,
        no_bid_size_usd=no_bid_size,   no_ask_size_usd=no_ask_size,
        yes_last=last_px,
        volume_24h=_to_float(poly_market.get("volume24hr")),
        volume_total=_to_float(poly_market.get("volume")),
        open_interest=None,  # Poly: requires on-chain subgraph, v0.2+
        source="platform_api",
        venue_updated_at=poly_market.get("updatedAt"),
        imputed_marker_fields=[],
    )


def kalshi_mark_from_market(cm_market: dict, kalshi_market: dict) -> dict:
    """Build a marks row from a Kalshi market payload."""
    yes_bid  = _to_float(kalshi_market.get("yes_bid_dollars"))
    yes_ask  = _to_float(kalshi_market.get("yes_ask_dollars"))
    no_bid   = _to_float(kalshi_market.get("no_bid_dollars"))
    no_ask   = _to_float(kalshi_market.get("no_ask_dollars"))
    last     = _to_float(kalshi_market.get("last_price_dollars"))

    # Sizes: Kalshi returns size in contracts (yes_bid_size_fp). USD-normalize = contracts * price.
    yes_bid_size_usd = _mult(kalshi_market.get("yes_bid_size_fp"), yes_bid)
    yes_ask_size_usd = _mult(kalshi_market.get("yes_ask_size_fp"), yes_ask)
    # Kalshi doesn't ship no_*_size directly — can be computed from YES side in binary markets (symmetric book). Leave null in v0.1.
    no_bid_size_usd  = None
    no_ask_size_usd  = None

    # Volume: Kalshi volume_fp is in contracts. Impute USD via last_price.
    volume_24h_usd   = _mult(kalshi_market.get("volume_24h_fp"), last)
    volume_total_usd = _mult(kalshi_market.get("volume_fp"),     last)
    oi_usd           = _mult(kalshi_market.get("open_interest_fp"), last)

    return _build_mark(
        market_id=cm_market["market_id"],
        yes_bid=yes_bid, yes_ask=yes_ask, no_bid=no_bid, no_ask=no_ask,
        yes_bid_size_usd=yes_bid_size_usd, yes_ask_size_usd=yes_ask_size_usd,
        no_bid_size_usd=no_bid_size_usd, no_ask_size_usd=no_ask_size_usd,
        yes_last=last,
        volume_24h=volume_24h_usd, volume_total=volume_total_usd,
        open_interest=oi_usd,
        source="platform_api",
        venue_updated_at=kalshi_market.get("updated_time"),
        imputed_marker_fields=["volume_24h_usd", "volume_total_usd", "open_interest_usd"],
    )


def _to_float(v):
    if v is None or v == "":
        return None
    return float(v)


def _mult(a, b):
    fa, fb = _to_float(a), _to_float(b)
    if fa is None or fb is None:
        return None
    return round(fa * fb, 2)


_mark_id_counter = 1


def _next_mark_id():
    global _mark_id_counter
    mid = _mark_id_counter
    _mark_id_counter += 1
    return mid


def _build_mark(market_id, yes_bid, yes_ask, yes_last, volume_24h, volume_total,
                open_interest, source, venue_updated_at,
                no_bid=None, no_ask=None,
                yes_bid_size_usd=None, yes_ask_size_usd=None,
                no_bid_size_usd=None, no_ask_size_usd=None,
                imputed_marker_fields=None) -> dict:

    mark = {
        "mark_id":              _next_mark_id(),
        "market_id":             market_id,
        "snapshot_date":         SNAPSHOT_DATE_STR,
        "snapshot_at":           RUN_AT,
        "source_updated_at":     venue_updated_at or RUN_AT,
        "yes_bid":               yes_bid,
        "yes_ask":               yes_ask,
        "no_bid":                no_bid,
        "no_ask":                no_ask,
        "yes_bid_size_usd":      yes_bid_size_usd,
        "yes_ask_size_usd":      yes_ask_size_usd,
        "no_bid_size_usd":       no_bid_size_usd,
        "no_ask_size_usd":       no_ask_size_usd,
        "yes_last_price":        yes_last,
        "implied_probability":   yes_last,   # binary: = last_price
        "volume_24h_usd":        volume_24h,
        "volume_total_usd":      volume_total,
        "open_interest_usd":     open_interest,
        "mark_method":           "venue_snapshot",
        "stale_flag":            False,
        "source_count":          1,
        "raw_payload":           None,  # Not committing the full blob in v0.1; API keeps raw elsewhere
    }

    fp = {}
    for f in ["yes_bid","yes_ask","no_bid","no_ask",
              "yes_bid_size_usd","yes_ask_size_usd","no_bid_size_usd","no_ask_size_usd",
              "yes_last_price","volume_24h_usd","volume_total_usd","open_interest_usd",
              "snapshot_at","source_updated_at"]:
        if mark.get(f) is not None:
            fp[f] = {"source": "platform_api"}
    if mark.get("implied_probability") is not None:
        fp["implied_probability"] = {"source": "derived"}
    for f in (imputed_marker_fields or []):
        if mark.get(f) is not None:
            fp[f] = {"source": "imputed"}
    # Venue-limited nulls
    for f, mark_f in [("no_bid","no_bid"),("no_ask","no_ask"),
                      ("no_bid_size_usd","no_bid_size_usd"),
                      ("no_ask_size_usd","no_ask_size_usd"),
                      ("open_interest_usd","open_interest_usd")]:
        if mark.get(mark_f) is None:
            fp[f] = {"source": "null_by_venue_limitation"}
    mark["field_provenance"] = fp
    return mark


# -----------------------------------------------------------------
# Specimen builders (per pattern)
# -----------------------------------------------------------------

def build_poly_per_market_event(spec, poly_data):
    """Iran / Netanyahu pattern: each Poly child market = distinct canonical question.

    Produces: N events, N markets, N marks.
    """
    autofill = spec.get("editorial_autofill", {})
    event_notes = autofill.get("editorial_notes", EDITORIAL_STUB)

    events, markets, marks = [], [], []
    for pm in poly_data["markets"]:
        slug = pm["slug"]
        event_id = generate_event_id(slug)

        cm_m = poly_market_to_cm(pm, event_id, spec["res_source_type_default"], autofill=autofill)
        markets.append(cm_m)

        ev = build_event(
            event_id=event_id,
            slug=slug,
            question=pm["question"],  # seed; editor refines
            category=spec["category"],
            tags=list(spec["tags"]),
            primary_market_id=cm_m["market_id"],
            catalyst_dates=[],  # editor fills per-event if desired
            editorial_notes=event_notes,
            question_source="platform_api",  # seeded from Poly; editor may rewrite
        )
        events.append(ev)

        marks.append(poly_mark_from_market(cm_m, pm))
    return events, markets, marks


def build_fed_cross_platform(spec):
    """Fed pattern: 1 canonical event, 4 Poly markets + 11 Kalshi markets, all → same event."""
    autofill = spec.get("editorial_autofill", {})
    kalshi_ticker_filter = spec.get("kalshi_event_ticker")

    poly_event = load_json("poly-event-fed.json")[0]
    kalshi_markets_response = load_json("kalshi-fed-apr-markets.json")
    kalshi_series = load_json("kalshi-fed-series.json")["series"]

    event_id = generate_event_id(spec["canonical_slug"])

    markets, marks = [], []
    # Poly markets — use autofill (which may override res_source_type_default to central_bank)
    for pm in poly_event.get("markets", []):
        cm_m = poly_market_to_cm(pm, event_id, spec["res_source_type_default"], autofill=autofill)
        markets.append(cm_m)
        marks.append(poly_mark_from_market(cm_m, pm))

    # Kalshi markets — filter to the configured event_ticker to avoid cross-series contamination
    for km in kalshi_markets_response["markets"]:
        if kalshi_ticker_filter and km.get("event_ticker") != kalshi_ticker_filter:
            continue
        cm_m = kalshi_market_to_cm(km, event_id, kalshi_series, "central_bank", autofill=autofill)
        markets.append(cm_m)
        marks.append(kalshi_mark_from_market(cm_m, km))

    # Primary = first Kalshi market (named source beats Poly UMA for headline clarity)
    kalshi_ms = [m for m in markets if m["platform"] == "kalshi"]
    primary = kalshi_ms[0] if kalshi_ms else markets[0]

    ev = build_event(
        event_id=event_id,
        slug=spec["canonical_slug"],
        question=spec["canonical_question"],
        category=spec["category"],
        tags=list(spec["tags"]),
        primary_market_id=primary["market_id"],
        catalyst_dates=[
            {"date": "2026-04-29", "event": "FOMC meeting Day 1"},
            {"date": "2026-04-30", "event": "FOMC statement + press conference"},
        ],
        editorial_notes=autofill.get("editorial_notes", EDITORIAL_STUB),
    )
    ev["primary_market_locked"] = True
    ev["field_provenance"]["primary_market_locked"] = {"source": "clearmarket_editorial"}
    ev["field_provenance"]["primary_market_id"] = {"source": "clearmarket_editorial"}
    ev["field_provenance"]["catalyst_dates"] = {"source": "clearmarket_editorial"}

    return [ev], markets, marks


def build_kalshi_shared_event(spec):
    """S&P 500 yearly pattern: 1 canonical event, Kalshi strike markets → same event."""
    autofill = spec.get("editorial_autofill", {})
    kalshi_ticker_filter = spec.get("kalshi_event_ticker")

    kalshi_markets_response = load_json("kalshi-inxy-markets.json")
    kalshi_series = load_json("kalshi-inxy-series.json")["series"]

    event_id = generate_event_id(spec["canonical_slug"])

    markets, marks = [], []
    for km in kalshi_markets_response["markets"]:
        # Filter to configured event_ticker to avoid cross-series contamination
        if kalshi_ticker_filter and km.get("event_ticker") != kalshi_ticker_filter:
            continue
        cm_m = kalshi_market_to_cm(km, event_id, kalshi_series, spec["res_source_type_default"], autofill=autofill)
        markets.append(cm_m)
        marks.append(kalshi_mark_from_market(cm_m, km))

    primary_idx = len(markets) // 2
    primary = markets[primary_idx]

    ev = build_event(
        event_id=event_id,
        slug=spec["canonical_slug"],
        question=spec["canonical_question"],
        category=spec["category"],
        tags=list(spec["tags"]),
        primary_market_id=primary["market_id"],
        catalyst_dates=[
            {"date": "2026-12-15", "event": "December FOMC meeting (last meaningful catalyst)"},
            {"date": "2026-12-31", "event": "S&P 500 final close of year"},
        ],
        editorial_notes=autofill.get("editorial_notes", EDITORIAL_STUB),
    )
    ev["primary_market_locked"] = True
    ev["field_provenance"]["primary_market_locked"] = {"source": "clearmarket_editorial"}
    ev["field_provenance"]["primary_market_id"] = {"source": "clearmarket_editorial"}
    ev["field_provenance"]["catalyst_dates"] = {"source": "clearmarket_editorial"}

    return [ev], markets, marks


# -----------------------------------------------------------------
# Derived-field population for denormalized specimen
# -----------------------------------------------------------------

def populate_derived(events, markets, marks):
    """Compute derived API fields and attach to each event / market / mark."""
    # Index helpers
    markets_by_event = {}
    for m in markets:
        markets_by_event.setdefault(m["event_id"], []).append(m)
    latest_mark_by_market = {m["market_id"]: m for m in marks}  # one mark per market in v0.1

    # Event-level derived
    for ev in events:
        ev_markets = markets_by_event.get(ev["event_id"], [])
        ev["venues_covered"] = sorted({m["platform"] for m in ev_markets})
        pmid = ev.get("primary_market_id")
        ev["current_primary_mark"] = latest_mark_by_market.get(pmid) if pmid else None
        ev["field_provenance"]["venues_covered"] = {"source": "derived"}
        if ev["current_primary_mark"] is not None:
            ev["field_provenance"]["current_primary_mark"] = {"source": "derived"}

    # Mark-level derived
    for mk in marks:
        if mk.get("yes_bid") is not None and mk.get("yes_ask") is not None:
            mk["spread"] = round(mk["yes_ask"] - mk["yes_bid"], 4)
            mk["mid"]    = round((mk["yes_bid"] + mk["yes_ask"]) / 2.0, 4)
        else:
            mk["spread"] = None
            mk["mid"]    = None
        mk["divergence_from_primary"] = None  # computed v0.2+ when multi-mark history exists
        mk["hours_since_source_update"] = 0.0 # fresh pull
        mk["field_provenance"]["spread"] = {"source": "derived"}
        mk["field_provenance"]["mid"]    = {"source": "derived"}
        mk["field_provenance"]["hours_since_source_update"] = {"source": "derived"}


# -----------------------------------------------------------------
# LLM enrichment pass (runs after deterministic build + populate_derived)
# -----------------------------------------------------------------

_EDITORIAL_PROSE_RULES = (
    "When referring to market dates, use the year stated in the provided question or description; never substitute a different year. "
    "Do NOT use internal enum values in prose (e.g., write 'UMA Optimistic Oracle' not 'uma_oracle'; 'Kalshi staff determination' not 'kalshi_staff'). "
    "For index or data-product markets, name the authoritative calculator or publisher as the real source (e.g., 'S&P Dow Jones Indices' for the S&P 500; 'Federal Reserve Board of Governors' for fed funds), not platform-shorthand references (e.g., 'Google Finance'). "
    "Platform-named shorthand is a secondary distribution channel, not the authoritative source."
)


def llm_underlying_reference(market: dict) -> str:
    system = (
        "You are ClearMarket's editorial engine, identifying the real-world data source "
        "that determines a prediction market's resolution. Respond with ONE factual sentence, "
        "max 40 words. No em-dashes. No marketing language. "
        "Start directly with the data source, institution, or document that resolves the market "
        "(a noun phrase, or 'X publishes/determines/announces ...'). NEVER open with framing such as "
        "'The underlying reference is', 'This market resolves', 'Resolution depends on', "
        "'The real-world reference is', or 'The data source is' — name the source itself. "
        + _EDITORIAL_PROSE_RULES
    )
    user = (
        f"Platform: {market['platform']}\n"
        f"Question: {market.get('question_raw', '')}\n"
        f"Description (trimmed): {(market.get('description_raw') or '')[:600]}\n"
        f"Resolution mechanism: {market.get('arbitration_model')}\n"
        f"Platform-named source: {market.get('resolution_source') or '(none)'}\n"
        f"Source URL: {market.get('source_citation') or '(none)'}\n"
        f"Market close_at (authoritative): {market.get('close_at')}\n"
        f"Market resolve_at (authoritative): {market.get('resolve_at')}\n"
        f"Market status: {market.get('status')}\n\n"
        f"Write the one-sentence underlying_reference. IMPORTANT: take any date/year from close_at or resolve_at as authoritative; never infer a later year."
    )
    return llm_call(user, system=system, max_tokens=100)


def llm_event_resolution_ontology(market: dict) -> str:
    """Generic, SUBJECT-FREE resolution reference for a multi-outcome EVENT (parent).

    OCC class->series: settlement is defined ONCE at the parent and inherited. This
    replaces the old per-event broadcast that copied one representative child's ref
    (naming that child's subject, e.g. 'SpaceX') onto every sibling. The subject is
    supplied separately per child via compose_child_reference(), so no child's
    identity ever leaks onto another. See event-child-resolution-fix-spec-2026-07-01.
    """
    system = (
        "You are ClearMarket's editorial engine. Describe generically how ANY outcome in a "
        "multi-outcome prediction market event resolves. Respond with ONE factual sentence, max 40 words. "
        "CRITICAL: NEVER name a specific candidate, company, person, ticker, or subject drawn from the markets. "
        "Naming one outcome's subject here corrupts every sibling market. Refer to the subject only generically "
        "('the listed company', 'the named candidate', 'the referenced outcome'). "
        "Name the data source, institution, or document that resolves the event, the mechanism, and the deadline. "
        "Start directly with the data source or the generic subject noun. NEVER open with framing such as "
        "'This market resolves', 'Market resolves', 'Resolution depends on', or 'The data source is'. "
        "No em-dashes. No marketing language. "
        + _EDITORIAL_PROSE_RULES
    )
    user = (
        f"Platform: {market['platform']}\n"
        f"Representative child question: {market.get('question_raw', '')}\n"
        f"Description (trimmed): {(market.get('description_raw') or '')[:600]}\n"
        f"Resolution mechanism: {market.get('arbitration_model')}\n"
        f"Platform-named source: {market.get('resolution_source') or '(none)'}\n"
        f"Source URL: {market.get('source_citation') or '(none)'}\n"
        f"Event resolve_at (authoritative): {market.get('resolve_at')}\n\n"
        f"Write the generic, subject-free event resolution reference. "
        f"Take any date/year from resolve_at as authoritative; never infer a later year."
    )
    return llm_call(user, system=system, max_tokens=100)


def compose_child_reference(subject: str | None, ontology: str) -> str:
    """Build a child's underlying_reference deterministically from the generic event
    ontology + the child's OWN subject. No LLM call, no cross-child contamination —
    the structural fix for the SpaceX/Anthropic broadcast bug. Word-boundary match so
    a short subject ('US') inside a larger token ('US Federal Reserve') still composes."""
    subject = (subject or "").strip()
    if not subject or not ontology:
        return ontology
    if re.search(r"\b" + re.escape(subject) + r"\b", ontology, re.I):
        return ontology
    return f"{subject}: {ontology}"


def llm_editorial_notes(event: dict, event_markets: list) -> str:
    system = (
        "You are ClearMarket's editorial engine. Write institutional-grade notes about a "
        "prediction market event for a hedge fund / data distributor / swap desk reader. "
        "Cover in order: (a) what the event tracks, (b) how the markets relate to each other, "
        "(c) one notable source or resolution caveat. "
        "\n\nCROSS-PLATFORM INSIGHT RULE: "
        "When markets from two platforms structure the same event differently (direction vs. rate level, "
        "binary outcome vs. continuous range, discrete tiers vs. strike thresholds, directional vs. magnitude), "
        "name the structural difference as the cross-platform insight. Use parallel sentence structure to make "
        "the contrast visible. For Fed-like events: Polymarket prices direction, Kalshi prices the rate level. "
        "For election-like events: one platform asks outcome, the other asks margin. Name what each platform "
        "is actually pricing, not the raw market count or shape. "
        "\n\nVOCABULARY RULE: "
        "Use standard industry terminology. For Fed/rates events: 'target rate', 'upper bound', 'policy rate', "
        "'rate level' are correct; do NOT use 'landing rate' (colloquial, non-standard). For election events: "
        "'margin of victory', 'outcome', 'vote share' are correct. Default to the term a derivatives-trading "
        "reader would use, not a retail-news term. "
        "\n\nMECHANISM NAMING RULE: "
        "When citing UMA (the Optimistic Oracle resolution protocol), always contextualize it as Polymarket's "
        "resolution mechanism. Use phrases like 'Polymarket's UMA Optimistic Oracle' or 'the UMA protocol "
        "Polymarket uses for resolution'. Never reference UMA standalone — institutional readers may not know "
        "what UMA is. For Kalshi's mechanism, 'Kalshi staff determination' is self-explanatory. "
        "\n\nRESOLVED MARKET RULE: "
        "For markets with status=resolved (past deadline, already settled), describe resolution state factually "
        "using only the resolved_at timestamp. Do NOT speculate about outcome causes, 'historical clarity', "
        "'settlement patterns', escalation trajectories, or why markets resolved the way they did. You have no "
        "ground truth about outcome determination; never invent interpretation or commentary. "
        "\n\nCRITICAL STYLE CONSTRAINTS (Bloomberg-density prose): "
        "Write 3–4 SHORT sentences as PLAIN PROSE. Each sentence MAX 15 words. One claim per sentence. "
        "Match the density of a Bloomberg company-description field: terse, factual, no filler. "
        "Target total length: 40–50 words. Do not pad to fill space. "
        "Prefer short declarative sentences. No comma-chained subordinate clauses. "
        "If a sentence runs over 15 words, split it. "
        "\n\nFORMATTING RULES (strict): "
        "Do NOT use any markdown formatting. "
        "No **bold**. No # headers. No bullet lists. No numbered lists. "
        "No section labels like 'What it tracks:' or 'Resolution note:'. "
        "Write continuous prose only. Output is stored inside a JSON string field. "
        "\n\nNo em-dashes. No marketing language. No academic prose. "
        + _EDITORIAL_PROSE_RULES
    )
    mkt_rows = event_markets[:20]
    # Pass underlying_reference (our editorial authoritative source) to the LLM,
    # NOT resolution_source (raw platform text) — prevents e.g. "Google Finance"
    # from displacing "S&P Dow Jones Indices" in generated prose.
    markets_summary = "\n".join(
        f"  - [{m['platform']}] {(m.get('question_raw') or '')[:100]} | "
        f"mechanism={m.get('arbitration_model')}, "
        f"authoritative source={(m.get('underlying_reference') or 'unknown')[:120]}"
        for m in mkt_rows
    )
    if len(event_markets) > 20:
        markets_summary += f"\n  - ... and {len(event_markets)-20} more markets"
    # Authoritative date anchor from the first market
    anchor_close = event_markets[0].get("close_at") if event_markets else None
    anchor_resolve = event_markets[0].get("resolve_at") if event_markets else None
    user = (
        f"Canonical question: {event['question']}\n"
        f"Category: {event['category']}\n"
        f"Seed tags: {event.get('tags', [])}\n"
        f"Representative market close_at (authoritative): {anchor_close}\n"
        f"Representative market resolve_at (authoritative): {anchor_resolve}\n"
        f"Markets under this event ({len(event_markets)}):\n"
        f"{markets_summary}\n\n"
        f"Write the editorial_notes paragraph (3-4 sentences). "
        f"IMPORTANT: derive dates/years from close_at or resolve_at; never infer a later year."
    )
    # Use Sonnet for editorial_notes — better constraint-following on the 15-word-sentence cap
    return llm_call(user, system=system, max_tokens=250, model=LLM_MODEL_SONNET)


def llm_tags(event: dict, event_markets: list) -> list:
    system = (
        "You generate 4-6 tags for a prediction market event. Format: lowercase-hyphenated strings. "
        "Mix thematic family tags, attribute tags (mechanism/structure), and entity-specific tags. "
        "Return ONLY a JSON array of strings. No preamble, no prose. "
        "Year tags must use the market's actual resolution year, as given in the prompt. "
        "Avoid tags that restate an enum value (e.g., 'uma-subjective' is fine as a characterizing tag; 'uma_oracle' is not)."
    )
    example = (event_markets[0].get("question_raw") if event_markets else "") or ""
    anchor_close = event_markets[0].get("close_at") if event_markets else None
    # Extract just the year from close_at for explicit injection
    anchor_year = str(anchor_close)[:4] if anchor_close else None
    user = (
        f"Event question: {event['question']}\n"
        f"Category: {event['category']}\n"
        f"Seed tags (include if still relevant): {event.get('tags', [])}\n"
        f"Example market: {example[:100]}\n"
        f"Market count: {len(event_markets)}\n"
        f"Market close_at (authoritative): {anchor_close}\n"
        f"Resolution year (authoritative, derived from close_at): {anchor_year}\n\n"
        f"Return JSON array of 4-6 tags. If you include a year tag, use the authoritative year above — do not drift."
    )
    raw = llm_call(user, system=system, max_tokens=120)
    # Strip ``` fencing if present
    if raw.startswith("```"):
        raw = raw.strip("`").lstrip("json").strip()
    try:
        tags = json.loads(raw)
        if isinstance(tags, list) and all(isinstance(t, str) for t in tags):
            tags = tags[:6]
            # Guarantee the event's category enum appears as a tag (deterministic, not LLM-dependent)
            category = event.get("category")
            if category and category not in tags:
                tags.insert(0, category)
                tags = tags[:6]
            return tags
    except Exception:
        pass
    return None


def llm_canonical_question(event: dict, markets: list | None = None) -> str:
    # Only rewrite when the current question is still raw platform text
    src = event.get("field_provenance", {}).get("question", {}).get("source")
    if src != "platform_api":
        return event["question"]
    raw = event.get("question", "") or ""

    # settlement date is CONTEXT ONLY — never forced onto the question, because the subject
    # year can legitimately differ from the settle year (e.g. '2026 deliveries' report in 2028).
    anchor = None
    for m in (markets or []):
        if m.get("resolve_at"):
            anchor = m["resolve_at"]; break

    system = (
        "Rewrite a prediction market question in clean grammatical English, "
        "preserving exact meaning, entities, and dates. Use 'Will X by DATE?' or equivalent. "
        "CRITICAL DATE RULE: use ONLY years/dates already present in the source question. "
        "NEVER introduce a specific year or date the source does not contain. If the source is "
        "relative ('this year', 'last year', 'the next election'), keep it relative — do NOT "
        "resolve it to a specific year. Do NOT change a source year to match the settlement date. "
        "Return ONLY the rewritten question. No preamble, no quotes."
    )
    user = raw if not anchor else f"{raw}\n\n(Settlement date, context only, do not inject: {anchor})"
    out = (llm_call(user, system=system, max_tokens=80) or "").strip()

    # Deterministic guard: reject a rewrite that FABRICATED a year present in neither the
    # source NOR the settlement date (the D bug: 'this year than last year' -> '2024 than 2023';
    # '2026 House' -> '2022 Midterms'). Adding the settlement year as a deadline IS allowed.
    src_years = set(re.findall(r"\b(20\d{2})\b", raw))
    # scope the allowed settlement year to the ANCHOR child only — a union over all siblings would
    # let a hallucinated year slip through whenever ANY rung happens to settle in that year.
    settle_years = set(re.findall(r"\b(20\d{2})\b", str(anchor))) if anchor else set()
    out_years = set(re.findall(r"\b(20\d{2})\b", out))
    if not out or (out_years - src_years - settle_years):
        return raw
    return out


# RCG factor rater — the FIVE LLM-judged factors, scored in ONE per-event call.
# Deterministic factor (arbiter) and the hybrid (source clarity, from the §2 verified-source
# layer) are computed in classify.grade_market; this supplies the rest. See METHODOLOGY.md §3.
RCG_LLM_FACTORS = ("trigger_objectivity", "contested_reality", "source_conflict",
                   "temporal_precision", "source_mutability")
_RCG_RATINGS = {"pass", "partial", "fail", "na"}
_RCG_SYSTEM = (
    "You are a resolution-risk rater for prediction markets. Given a market's resolution "
    "criteria, rate FIVE factors that determine how cleanly it will resolve. "
    "Rate each pass | partial | fail | na.\n\n"
    "trigger_objectivity (ALWAYS rate, never na): does resolution turn on an objective, "
    "measurable, publicly-verifiable trigger (a number, a dated official action, a clearly "
    "defined event)? pass = objective and measurable; partial = mostly objective with a "
    "discretionary edge; fail = hinges on subjective judgment about whether something "
    "'counts' (vague qualitative criteria, e.g. resolution by a 'consensus of credible "
    "reporting' with no named authoritative source).\n"
    "contested_reality (ALWAYS rate, never na): is the underlying ground-truth fact neutral, or "
    "is it controlled/disputed by an interested party who shapes the RECORD of what happened? "
    "pass = neutral and independently verifiable, OR the interested party is merely the SUBJECT of "
    "a publicly-verifiable announcement or action ('X publicly announces Y' is verifiable even though "
    "X is interested); partial = some dispute but largely verifiable; fail = the ground truth itself is "
    "reported, controlled, or disputed by a party with a stake in the outcome (a government reporting "
    "its own election, combatants narrating a clash) with no neutral record.\n"
    "source_conflict (na if there is only ONE source / a single deciding authority): only fires when TWO "
    "OR MORE GENUINELY COMPETING sources — independent authorities that could return CONTRADICTORY "
    "answers — are named with NO precedence. pass = 2+ competing sources WITH a stated conflict/fallback "
    "rule; fail = 2+ competing sources that could disagree with NO rule; na = a single source/authority, "
    "OR a named PRIMARY with an informal/corroborating fallback (e.g. 'official X, however a consensus of "
    "credible reporting may also be used' — the primary decides, the fallback merely corroborates), OR "
    "multiple pages/links of the SAME source. A subjective 'consensus of credible reporting' standard with "
    "no named authority is NOT a source conflict — its weakness is trigger subjectivity; rate it there. "
    "An ANY-OF decision rule over a source menu ('at least one listed source reports X', with an evidence "
    "standard) on a ONE-SIDED occurrence question (did X happen by T) is ALSO NOT a conflict — the rule "
    "states which report controls (the qualifying affirmative one); silence from other sources is not a "
    "contradictory answer. Rate that menu's weakness on the commitment axis, not here. An any-of menu on a "
    "TWO-SIDED question (who won, what a court ruled — where two outlets could satisfy the rule with "
    "OPPOSITE outcomes) DOES fail.\n"
    "temporal_precision (rate for every market; na only if truly inapplicable): is the controlling "
    "timestamp/cutoff precise and aligned with when the source updates? pass = precise and aligned; "
    "partial = minor ambiguity; fail = ambiguous timing or source-update lag could flip the outcome.\n"
    "source_mutability (rate for every market; na only if there is genuinely no data source): can the "
    "resolution source be edited or tampered with after the fact without a snapshot rule? pass = immutable "
    "source or a snapshot/archival rule is specified; partial = some mutability risk; fail = editable/"
    "tamperable source (live map, single sensor, editable page) with no snapshot.\n\n"
    "Return ONLY a JSON object mapping each factor to {\"rating\": \"...\", \"why\": \"<=12 words\"}. "
    "No preamble, no prose."
)


def llm_rcg_factors(event: dict, event_markets: list) -> dict | None:
    """Per-event Haiku rating of the five LLM-judged RCG factors. One call per event;
    the ratings apply to every market in the event's strike ladder (METHODOLOGY.md §3).
    Returns {factor: {"rating": pass|partial|fail|na, "why": str}} or None on failure
    (None leaves grade_market at 'pending', the safe default)."""
    if not event_markets:
        return None
    rep = next((m for m in event_markets
                if m.get("market_id") == event.get("primary_market_id")), event_markets[0])
    criteria = (rep.get("resolution_rules_raw") or rep.get("description_raw") or "").strip()
    if not criteria:
        return None
    # Full source picture, not just the first name — source_conflict (the tie-break factor)
    # judges precedence over MULTIPLE sources and was previously blind to the list/count.
    srcs = rep.get("resolution_source_list") or []
    if srcs:
        names = "; ".join(filter(None, ((s.get("name") or s.get("url")) for s in srcs[:8])))
        src_desc = f"{len(srcs)} listed — {names}" + (" …" if len(srcs) > 8 else "")
    else:
        src_desc = rep.get("resolution_source") or "none / subjective"
    commitment = rep.get("source_commitment_subtype")
    user = (
        f"Question: {event.get('title_normalized') or event.get('question')}\n"
        f"Category: {event.get('category')}\n"
        f"Resolution source(s): {src_desc}\n"
        + (f"Source commitment (pre-judged): {commitment}\n" if commitment else "")
        + f"Arbiter: {rep.get('arbitration_model')}\n\n"
        f"Resolution criteria:\n{criteria[:1800]}"
    )
    # max_tokens 700: 420 truncated long-"why" responses on big ladder events, and the
    # truncated JSON then poisoned the cache. validate keeps unparseable output out of
    # the cache entirely; raw_decode tolerates prose the model appends after the JSON.
    def _parse(text: str):
        t = text
        if t.startswith("```"):
            t = t.strip("`").lstrip("json").strip()
        try:
            obj, _ = json.JSONDecoder().raw_decode(t)
            return obj if isinstance(obj, dict) else None
        except Exception:
            return None

    raw = llm_call(user, system=_RCG_SYSTEM, max_tokens=700,
                   validate=lambda t: _parse(t) is not None)
    data = _parse(raw)
    if data is None:
        return None
    out = {}
    for f in RCG_LLM_FACTORS:
        v = data.get(f)
        rating = (v.get("rating") if isinstance(v, dict) else v) if v is not None else None
        why = v.get("why", "") if isinstance(v, dict) else ""
        rating = (rating or "").strip().lower()
        if rating not in _RCG_RATINGS:
            rating = "na"
        out[f] = {"rating": rating, "why": (why or "")[:80]}
    # grade_market gates on these two always-on factors; if the model couldn't produce a
    # usable value for either, bail to 'pending' rather than grade on a guess.
    if out["trigger_objectivity"]["rating"] == "na" or out["contested_reality"]["rating"] == "na":
        return None
    return out


# Versioned like a schema migration: bump on ANY wording change to the commitment rubric, so a
# grade change between vintages is always attributable to "rubric changed" or "venue text changed"
# — never model drift. Stamped into field_provenance + the rcg audit object on every judgment.
# (v3.6.2 bumps on an EXTRACTION repair, not rubric wording: url-only list entries are now
# host-named, unlocking evidence the gate could never see — judgments change systematically.)
SOURCE_RUBRIC_VERSION = "v3.6.2-2026-07-06"


def url_host(u) -> str | None:
    """Domain of a URL ('https://www.federalreserve.gov/x' -> 'federalreserve.gov').

    Used to NAME url-only source-list entries at build time. Rationale (FOMC-ladder eyeball
    finding, 2026-07-06): the anti-hallucination gate accepts a named claim only on
    verbatim-traceable evidence — a name in the venue text or source list. Poly URL candidates
    carried name=None, so the class was structurally locked out of 'named' even when the URL
    was federalreserve.gov and the LLM judged correctly (705 markets gate-demoted). This is
    deterministic and makes NO authority judgment — cnn.com gets named exactly like
    federalreserve.gov; the LLM still decides what counts as an authority."""
    if not u or not isinstance(u, str):
        return None
    try:
        from urllib.parse import urlparse
        host = (urlparse(u if "://" in u else "https://" + u).netloc or "").lower()
        host = host.split("@")[-1].split(":")[0]
        return (host[4:] if host.startswith("www.") else host) or None
    except Exception:
        return None

_SOURCE_COMMITMENT_SYSTEM = (
    "You classify a prediction market's SOURCE COMMITMENT for a resolution-clarity grade, "
    "INDEPENDENT of any venue self-assessment. Commitment = whether the market commits to a "
    "concrete controlling source of record. It is NOT about whether the outcome is objective.\n\n"
    "Classes:\n"
    "- named: a single concrete institutional AUTHORITY is the source of record — a government or "
    "statistics agency (any country), regulator, central bank, exchange, court/official register, "
    "a benchmark administrator or index calculator with a published methodology (e.g. CF "
    "Benchmarks), or (for questions about a specific company) that issuer's own official "
    "filings/announcements. A defined MECHANISM over "
    "multiple sources is also named — REGARDLESS of whether the sources are general-news outlets "
    "(the mechanism, not the outlet type, is the commitment): mechanism=precedence ONLY when the "
    "rule states an ORDER — which source controls if they conflict, or a fallback used only when "
    "the primary is unavailable; mechanism=quorum when N sources must agree (a stated fallback for "
    "no-quorum is fine). If you output mechanism=precedence or quorum, the commitment MUST be "
    "named. Distinguish fallback types: an ORDERED, CONDITION-TRIGGERED fallback ('if the primary "
    "has not resolved it when/by X, then Y controls') IS precedence — named. An UNORDERED, "
    "OPTIONAL alternative ('however a consensus of credible reporting may suffice / may also be "
    "used') states no order — NOT precedence; that is the Venezuela failure shape -> "
    "uncommitted_placeholder.\n"
    "- committed_secondhand: the venue commits to exactly ONE concrete, named source that is NOT "
    "an institutional authority — a commercial data aggregator or subscription data platform "
    "(e.g. Fiscal.ai, Google Finance) or a single news/wire/sports outlet as the sole controlling "
    "source. This is a real commitment (one checkable source, unlike a placeholder or menu), but "
    "a secondhand one: the source re-publishes numbers or results whose authority lies elsewhere "
    "(the issuer's own filings, the league, the agency), and no rule says what controls if they "
    "disagree. A data platform counts as an authority (-> named) ONLY when it is the designated "
    "administrator/calculator of the quantity itself with a published methodology; a platform "
    "re-publishing company metrics is committed_secondhand.\n"
    "- uncommitted_placeholder: names a CATEGORY not an authority ('a consensus of credible "
    "reporting', 'official sources'), OR a MENU of two or more interchangeable general-news / wire "
    "outlets (ABC, Fox News, CNN, MSNBC, Reuters, AP, The Information, Puck, CoinDesk, etc.) with NO "
    "single controlling authority and NO tie-break rule. A general-news, wire, or sports outlet "
    "(including ESPN) is NOT an institutional authority.\n"
    "- uncommitted_illustrative: a source gestured at with a hedge ('for example', 'e.g.', 'such "
    "as') — a candidate, not a commitment.\n"
    "- none: no source language at all — neither a listed source nor any source language in the "
    "rules text.\n\n"
    "ALSO read the rules text for sources named in prose (with or without a URL). Report every "
    "concrete source/authority the venue's own text names in prose_sources, each copied EXACTLY "
    "as it appears in the text (a verbatim substring — never paraphrase, never invent).\n\n"
    "SEPARATELY, in authorities_in_list, report which entries of the venue's source LIST are "
    "non-news institutional authorities (government/statistics agency, regulator, central bank, "
    "exchange, court/register, benchmark administrator/index calculator with a published "
    "methodology — NOT news, wire, or sports outlets, and NOT commercial data aggregators or "
    "subscription data platforms such as Fiscal.ai or Google Finance; when in doubt, exclude). "
    "Copy each name verbatim from the list. This is an extraction, independent of your "
    "commitment judgment.\n\n"
    "CALIBRATION EXAMPLES (mechanism boundary):\n"
    "- 'Reuters and AP must agree; if they disagree, this market resolves NO' -> named, "
    "mechanism=quorum (N-must-agree with a stated outcome on disagreement; outlet type "
    "irrelevant — the mechanism is complete).\n"
    "- 'resolves per official information from Venezuela; a credible consensus of credible "
    "reporting will also be used' -> uncommitted_placeholder (two co-equal paths, no order — "
    "this rule failed in reality).\n"
    "- 'resolves once all listed outlets call the race for the same candidate; if they have "
    "not, resolves based on official certification' -> named, mechanism=quorum (quorum plus "
    "an ordered, condition-triggered fallback).\n"
    "- Source list is exactly 'Fiscal.ai' for 'Will <company> report above N <metric>?' -> "
    "committed_secondhand (one concrete checkable source, but a data aggregator re-publishing "
    "the issuer's numbers — not the issuer's own filings, and no rule for a disagreement).\n\n"
    "Judge only from the sources and rules given; never invent a source. Return ONLY JSON:\n"
    "{\"commitment\": \"named|committed_secondhand|uncommitted_illustrative|uncommitted_placeholder|none\",\n"
    " \"source_of_record\": \"<the committed source's name (the authority for named, the "
    "secondhand source for committed_secondhand), copied VERBATIM from the venue text or source list>\" or null,\n"
    " \"mechanism\": \"single_authority|precedence|quorum\" or null,\n"
    " \"primary_source_number\": <number of the listed source that controls, or 0>,\n"
    " \"prose_sources\": [\"<verbatim name>\", ...],\n"
    " \"authorities_in_list\": [\"<verbatim name from the list>\", ...],\n"
    " \"why\": \"<=40 words\"}"
)


def llm_source_commitment(market: dict) -> dict | None:
    """LLM source-commitment classification — ONE reading-comprehension judgment per event over
    the full deterministically-extracted source list + the rules prose. Absorbs the retired
    standalone select-primary call (primary_source_number picks BY INDEX among listed candidates,
    so it can never mint a URL) and surfaces prose-named authorities (verbatim-gated below).
    Returns {commitment, source_of_record, mechanism, primary_url, prose_sources, why,
    rubric_version} or None on LLM failure (caller MUST fail closed — spec B1)."""
    srcs = market.get("resolution_source_list") or (
        [{"name": market.get("resolution_source"), "url": market.get("source_citation")}]
        if market.get("resolution_source") else [])
    rules = (market.get("resolution_rules_raw") or "").strip()
    if not srcs and not rules:
        # deterministic: literally nothing to read — no structured source AND no rules text.
        # (A prose-only market is NOT short-circuited; the LLM reads its rules below.)
        return {"commitment": "none", "source_of_record": None, "mechanism": None,
                "primary_url": None, "prose_sources": [], "why": "no source and no rules text",
                "rubric_version": SOURCE_RUBRIC_VERSION}
    src_lines = "\n".join(
        f"  {i}. {s.get('name') or '(unnamed)'}" + (f"  [{s.get('url')}]" if s.get('url') else "")
        for i, s in enumerate(srcs, 1)) or "  (none listed)"
    user = (
        f"Question: {market.get('question_raw') or ''}\n"
        f"Sources the venue lists ({len(srcs)}):\n{src_lines}\n\n"
        f"Resolution rules:\n{rules[:2400] or '(none provided)'}\n\n"
        f"Classify the source commitment."
    )

    def _parse(text: str):
        t = text.strip()
        if t.startswith("```"):
            t = t.strip("`").lstrip("json").strip()
        try:
            obj, _ = json.JSONDecoder().raw_decode(t)
            return obj if isinstance(obj, dict) else None
        except Exception:
            return None

    raw = llm_call(user, system=_SOURCE_COMMITMENT_SYSTEM, max_tokens=300,
                   validate=lambda t: _parse(t) is not None)
    d = _parse(raw)
    if d is None:
        return None
    c = (d.get("commitment") or "").strip().lower()
    if c not in ("named", "committed_secondhand", "uncommitted_illustrative",
                 "uncommitted_placeholder", "none"):
        return None

    # --- verbatim gates: the LLM judges; it never mints an identifier ---
    # Word-boundary match, NOT bare substring: 'SEC' must not pass via 'second'/'consecutive',
    # 'Fed' via 'federal', 'AP' via 'capture' (swarm-confirmed gate bypass, 2026-07-03).
    def _verbatim(needle: str, haystack: str) -> bool:
        return bool(re.search(r"(?<![A-Za-z0-9])" + re.escape(needle) + r"(?![A-Za-z0-9])",
                              haystack, re.IGNORECASE))
    hay = rules + "\n" + src_lines
    sor = d.get("source_of_record")
    if isinstance(sor, str):
        sor = sor.strip() or None
        if sor and not _verbatim(sor, hay):
            sor = None          # gated: not traceable to venue text/list
        # Kalshi series templates ship UNFILLED placeholder tokens ('official representatives
        # or offices of <person>') — verbatim-present in the list but not a real source name.
        # Never display or commit to one (Trump-Wisconsin eyeball finding, 2026-07-05).
        if sor and "<" in sor:
            sor = None
    else:
        sor = None
    mech = d.get("mechanism") if d.get("mechanism") in ("single_authority", "precedence", "quorum") else None
    prose = []
    for p in (d.get("prose_sources") or [])[:8]:
        p = p.strip() if isinstance(p, str) else ""
        # min length 3: a 1-2 char "source" is noise even when it appears verbatim
        if len(p) >= 3 and _verbatim(p, rules):
            prose.append(p)
    purl = None
    try:
        n = int(d.get("primary_source_number") or 0)
        if 1 <= n <= len(srcs):
            purl = srcs[n - 1].get("url")   # pick-by-index among real candidates only
    except (TypeError, ValueError):
        pass
    why = (d.get("why") or "")[:300]

    # DETERMINISTIC reconciliation (the C-floor authority-in-menu rule, applied in code over the
    # model's gated extraction — Step A/B split): if the venue's own source list carries a
    # non-news institutional authority, the market is committed to THAT authority, whether or not
    # the rules prose separately references it. The model extracts (verbatim-gated against the
    # list); this rule decides. Protects the 63 authority-bearing series the v1 self-audit caught.
    list_names = {(s.get("name") or "").strip().lower() for s in srcs}
    # '<' excludes unfilled venue-template tokens ('official government sources of <area>') —
    # a placeholder entry must never reconcile a menu up to 'named' (2026-07-05).
    auths = [a.strip() for a in (d.get("authorities_in_list") or [])
             if isinstance(a, str) and a.strip() and "<" not in a
             and a.strip().lower() in list_names]
    if auths and c != "named":
        c = "named"
        sor = sor or auths[0]
        mech = mech or "single_authority"
        why = (why + " [reconciled: non-news authority present in venue source list]")[:300]
    elif auths and c == "named" and sor is None:
        # named judgment whose paraphrased source name failed the verbatim gate, but a listed
        # authority backs it — display the verbatim list name rather than nothing (v3.6.2)
        sor = auths[0]

    # A 'named' claim must survive its own evidence: if the gate nulled the source_of_record,
    # no mechanism (precedence/quorum) carries the commitment, and no listed authority backs it,
    # the named class rests on nothing traceable — fail closed rather than ship an uncapped
    # grade on a hallucinated authority (swarm finding, 2026-07-03). committed_secondhand gets
    # the same treatment: its whole claim is "one concrete checkable source", so an untraceable
    # source name leaves nothing behind the commitment.
    if c in ("named", "committed_secondhand") and sor is None \
            and mech not in ("precedence", "quorum") and not auths:
        label = "named" if c == "named" else "secondhand"
        c = "uncommitted_placeholder"
        mech = None
        why = (why + f" [demoted: {label} claim had no gate-surviving evidence]")[:300]

    return {"commitment": c, "source_of_record": sor, "mechanism": mech,
            "primary_url": purl, "prose_sources": prose,
            "why": why, "rubric_version": SOURCE_RUBRIC_VERSION}


def enrich_with_llm(events: list, markets: list, enabled: bool = True):
    """Overwrite rule-based autofill with per-market/per-event LLM output.

    If LLM call fails for a field, the rule-based value is retained.
    """
    if not enabled:
        return
    markets_by_event = {}
    for m in markets:
        markets_by_event.setdefault(m["event_id"], []).append(m)

    # 1. Per-market: underlying_reference
    print(f"  [llm] enriching {len(markets)} markets (underlying_reference)... ", end="", flush=True)
    ok = 0
    for m in markets:
        try:
            m["underlying_reference"] = llm_underlying_reference(m)
            m["field_provenance"]["underlying_reference"] = {"source": "clearmarket_editorial", "ai_drafted": True}
            ok += 1
        except Exception as e:
            print(f"\n    market {m['market_id']}: {e}", file=sys.stderr)
    print(f"{ok}/{len(markets)} ok")

    # 2. Per-event: editorial_notes, tags, canonical question
    print(f"  [llm] enriching {len(events)} events (editorial_notes, tags, canonical question)... ", end="", flush=True)
    for ev in events:
        ev_markets = markets_by_event.get(ev["event_id"], [])
        try:
            ev["editorial_notes"] = llm_editorial_notes(ev, ev_markets)
            ev["field_provenance"]["editorial_notes"] = {"source": "clearmarket_editorial", "ai_drafted": True}
        except Exception as e:
            print(f"\n    event {ev['event_id']} editorial_notes: {e}", file=sys.stderr)
        try:
            new_tags = llm_tags(ev, ev_markets)
            if new_tags:
                ev["tags"] = new_tags
                ev["field_provenance"]["tags"] = {"source": "clearmarket_editorial", "ai_drafted": True}
        except Exception as e:
            print(f"\n    event {ev['event_id']} tags: {e}", file=sys.stderr)
        try:
            new_q = llm_canonical_question(ev, ev_markets)
            if new_q and new_q != ev["question"]:
                ev["question"] = new_q
                ev["field_provenance"]["question"] = {"source": "clearmarket_editorial", "ai_drafted": True}
        except Exception as e:
            print(f"\n    event {ev['event_id']} question: {e}", file=sys.stderr)
    print("done")


# -----------------------------------------------------------------
# Write specimen bundle
# -----------------------------------------------------------------

def count_ai_drafted(events, markets):
    """Count fields that carry the ai_drafted=True marker in field_provenance.

    Matches what Jeremy will actually see when grepping specimen files.
    """
    counts = {
        "markets.underlying_reference":    0,
        "markets.resolution_source":  0,
        "events.editorial_notes":          0,
        "events.tags":                     0,
        "events.question":                 0,
    }

    def is_ai(fp: dict, field: str) -> bool:
        return bool(fp.get(field, {}).get("ai_drafted"))

    for m in markets:
        fp = m.get("field_provenance", {})
        if is_ai(fp, "underlying_reference"):
            counts["markets.underlying_reference"] += 1
        if is_ai(fp, "resolution_source"):
            counts["markets.resolution_source"] += 1
    for e in events:
        fp = e.get("field_provenance", {})
        if is_ai(fp, "editorial_notes"):
            counts["events.editorial_notes"] += 1
        if is_ai(fp, "tags"):
            counts["events.tags"] += 1
        if is_ai(fp, "question"):
            counts["events.question"] += 1
    return counts


def build_review_note(counts: dict, stubs_remaining: int) -> str:
    lines = [
        "This specimen was generated by the Enhancement Script.",
        "AI-drafted fields are populated by Haiku 4.5 with per-event / per-market prompts.",
        "Scan the fields listed below; edit anything off-voice or factually wrong in place. No flags to clear.",
        "",
        "AI-drafted field counts in this specimen:",
    ]
    for k, v in counts.items():
        if v:
            lines.append(f"  - {v} × {k}")
    lines.append("")
    lines.append("Where AI draws the line (rules in enhance.py):")
    lines.append("  - Kalshi `resolution_source` / `source_citation` ALWAYS pulled from series `settlement_sources`. No UMA fallback ever.")
    lines.append("  - Polymarket `resolution_source` uses editorial default ('Credible news reporting — subjective') ONLY when the Poly API ships empty.")
    lines.append("  - `underlying_reference`: per-market Haiku draft, anchored on market close_at for authoritative dates.")
    lines.append("  - `editorial_notes`: per-event Haiku draft, 2-3 sentences of institutional framing.")
    lines.append("  - `tags`: 4-6 per event, mix of thematic/attribute/entity, anchored on authoritative year from close_at.")
    lines.append("  - `question`: Haiku rewrites raw platform prose into canonical 'Will X by DATE?' grammar when needed.")
    if stubs_remaining:
        lines.append("")
        lines.append(f"WARNING: {stubs_remaining} fields still contain the literal TO_BE_FILLED_BY_EDITOR stub. Fill manually.")
    return "\n".join(lines)


def write_specimen(spec_id, events, markets, marks, resolution_log):
    outdir = OUTPUT_DIR / spec_id
    outdir.mkdir(parents=True, exist_ok=True)

    stubs_remaining = sum(
        1 for obj in [*events, *markets]
        for v in obj.values()
        if v == EDITORIAL_STUB
    )
    ai_drafted = count_ai_drafted(events, markets)

    bundle = {
        "_meta": {
            "specimen_id":    spec_id,
            "generated_at":   RUN_AT,
            "schema_version": "v0.1.0",
            "event_count":    len(events),
            "market_count":   len(markets),
            "mark_count":     len(marks),
            "resolution_log_count":    len(resolution_log),
            "editor_stubs_remaining":  stubs_remaining,
            "ai_drafted_counts":       ai_drafted,
            "editorial_review_notes":  build_review_note(ai_drafted, stubs_remaining),
        },
        "events":         events,
        "markets":        markets,
        "marks":          marks,
        "resolution_log": resolution_log,
    }
    (outdir / "specimen.json").write_text(json.dumps(bundle, indent=2, default=str))
    total_ai = sum(ai_drafted.values())
    print(f"  → wrote {outdir / 'specimen.json'}")
    print(f"    events={len(events)}  markets={len(markets)}  marks={len(marks)}  stubs={stubs_remaining}  ai_drafted={total_ai}")


# -----------------------------------------------------------------
# Main
# -----------------------------------------------------------------

def main():
    llm_enabled = "--no-llm" not in sys.argv
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    print(f"ClearMarket Enhancement Script — run at {RUN_AT}")
    print(f"Raw:    {RAW_DIR}")
    print(f"Output: {OUTPUT_DIR}")
    print(f"LLM enrichment: {'ON (Haiku 4.5)' if llm_enabled else 'OFF (--no-llm)'}\n")

    for spec in SPECIMENS:
        print(f"[{spec['id']}]  pattern={spec['pattern']}")

        if spec["pattern"] == "poly_per_market_event":
            poly_data = load_json(spec["sources"][0])
            events, markets, marks = build_poly_per_market_event(spec, poly_data)
        elif spec["pattern"] == "shared_event_cross_platform":
            events, markets, marks = build_fed_cross_platform(spec)
        elif spec["pattern"] == "kalshi_shared_event":
            events, markets, marks = build_kalshi_shared_event(spec)
        else:
            raise ValueError(f"unknown pattern: {spec['pattern']}")

        populate_derived(events, markets, marks)
        enrich_with_llm(events, markets, enabled=llm_enabled)
        # re-populate derived after LLM enrichment (editorial_notes might flow into current_primary_mark display, tags into venues_covered, etc. — defensive)
        populate_derived(events, markets, marks)
        write_specimen(spec["id"], events, markets, marks, resolution_log=[])
        print()

    # Summary
    print("=" * 60)
    print("Run complete.")
    print(f"CLOB fetches: {_clob_stats['fetches']} new, {_clob_stats['cache_hits']} cache hits, {_clob_stats['failures']} failures")
    # LLM stats per model
    PRICING = {
        LLM_MODEL_HAIKU:  {"in": 1.0,  "out": 5.0},
        LLM_MODEL_SONNET: {"in": 3.0,  "out": 15.0},
    }
    total_cost = 0.0
    for model, s in _llm_stats.items():
        tok_in, tok_out = s['input_tokens'], s['output_tokens']
        p = PRICING.get(model, {"in": 1.0, "out": 5.0})
        cost = (tok_in / 1_000_000) * p["in"] + (tok_out / 1_000_000) * p["out"]
        total_cost += cost
        short_name = model.split("-")[1]  # "haiku" or "sonnet"
        print(f"{short_name:7s}: {s['calls']:3d} new, {s['cache_hits']:3d} cache hits  "
              f"in={tok_in:,}  out={tok_out:,}  ≈${cost:.4f}")
    print(f"Total LLM cost: ${total_cost:.4f}")
    print("=" * 60)


if __name__ == "__main__":
    main()
