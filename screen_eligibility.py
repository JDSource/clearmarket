#!/usr/bin/env python3
"""Regulatory eligibility screen: stamp every market with pass/review/fail
against a named regime's distribution terms. Reads the served bundle; prints
the funnel by default; --write emits web/data/eligibility-<regime>.json for
the site/API build to join in.

Regimes are config, not code: each is a rule-set over fields the bundle
already carries. Current regime: CIRO Administrative Bulletin 26-0215
(Oct 16, 2026; Canadian dealers offering event contracts under IDPC Rule
2246(2)). It replaced the terms of Bulletin 26-0076 (Mar 26, 2026), which stays
in REGIMES so any past result can be reproduced.

What 26-0215 changed for the screen (Appendix A, verified against the CIRO PDF
2026-12-29):
  - Section 1 now carries an INDICATOR test and an OUTCOME-DATA test ("derived
    from an authoritative source..."). Source commitment is therefore an
    eligibility term under this regime: a core-subject contract with no named
    source, or a source outside the authoritative classes, is held for review.
    (Under 26-0076 source was diligence metadata only.)
  - The bulletin's own examples exclude corporate events (IPO, acquisition,
    employer terminations) from the permitted categories -> not_eligible.
  - Environmental widened from global temperature to any "climate or other
    environmental indicator published by a recognized governmental, scientific
    or meteorological authority" (measured rainfall is the bulletin's example).
  - Section 3 names sports and entertainment. Section 5 bars displaying any
    non-permitted contract to clients.

Three-state output, deliberately (public vocabulary — never pass/fail, so a
jurisdiction-scoping fact cannot be misread as market quality):
  eligible     — clears every Appendix A term mechanically (candidate
                 category, >=30d maturity, core subject-matter match)
  review       — clears mechanical terms; needs documented judgment
                 (S1 penumbra, S1 unenumerated category, S3 language flag)
  not_eligible — misses a mechanical term

The source-name -> class mapping below is the adjudication surface: every
entry is a judgment call to be reviewed, not an oracle. Unmatched named
sources NEVER silently pass — they land in review.

This is screening data to support a dealer's own determination. It is not a
compliance opinion.
"""
import argparse
import json
import re
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BUNDLE = ROOT / "web/data/universe-enriched-linked.json"

# ---------------------------------------------------------------------------
# Source classification.
# class -> tier:  pass-tier classes satisfy "verifiable through official
# government or institutional sources" mechanically; review-tier classes are
# named-and-credible but need judgment against the regime's literal language.
# Patterns are case-insensitive regex fragments matched against the named
# resolution_source string.
# ---------------------------------------------------------------------------
SOURCE_CLASSES = [
    # --- pass tier ---------------------------------------------------------
    ("gov_federal", "pass", [
        r"bureau of labor statistics", r"\bbls\b", r"bureau of economic analysis", r"\bbea\b", r"\bfred\b",
        r"federal reserve", r"fred\.stlouisfed", r"u\.?s\.? treasury", r"department of the treasury",
        r"library of congress", r"united states congress", r"white house",
        r"supreme court", r"federal election commission", r"securities and exchange commission",
        r"\bcdc\b", r"centers for disease control",
        r"\bnoaa\b", r"national oceanic and atmospheric", r"national weather service",
        r"energy information administration", r"\beia\b",
        r"census bureau", r"internal revenue service", r"\bcbo\b", r"congressional budget office",
        r"department of (state|defense|justice|energy|commerce|agriculture)",
        r"usda(\.gov)?\b", r"usgs(\.gov)?\b", r"\bnasa\b", r"\bfda\b", r"\bfaa\b",
        r"office of personnel management", r"social security administration",
    ]),
    ("gov_state_local", "pass", [
        r"secretary of state", r"county clerk", r"board of elections",
        r"us state governments", r"state government", r"governor'?s office",
        r"rent guidelines board",
    ]),
    ("gov_foreign_official", "pass", [
        # National statistics agencies / official bodies outside the US
        r"ibge(\.gov\.br)?", r"statistics canada", r"statcan", r"eurostat",
        r"office for national statistics", r"\bons\b",
    ]),
    ("exchange_official", "pass", [
        # Exchange/venue official data — institutional sources
        r"theice\.com", r"intercontinental exchange", r"\bcme\b(?! group rumor)",
        r"new york stock exchange", r"\bnyse\b", r"nasdaq\.com",
    ]),
    ("official_authority_generic", "pass", [
        # Kalshi series rules that name the CLASS of official authority
        # ("the official election authority responsible for certifying
        # results in <geography>"). Points at a government source; instance
        # resolves per market. NOTE: 299 markets carry a literal unfilled
        # "<geography>" template — flagged in stats, kept pass-tier because
        # the committed class is governmental.
        r"official election authority", r"election authority responsible",
        r"official certifying authority",
    ]),
    ("intl_official", "pass", [
        r"united nations", r"\bimf\b", r"international monetary fund",
        r"world bank", r"european central bank", r"\becb\b", r"\bnato\b",
        r"world health organization", r"\bwho\b", r"\bopec\b",
        r"bank of (england|canada|japan)",
    ]),
    ("regulated_benchmark", "pass", [
        # FCA-regulated benchmark administrators et al.
        r"cf benchmarks",
    ]),
    ("institutional_data", "pass", [
        r"statistical review of world energy",  # Energy Institute
        r"energy institute",
        r"s ?& ?p\b", r"standard *& *poor", r"msci\b", r"nasdaq\b.*(index|official)",
    ]),
    # --- review tier -------------------------------------------------------
    ("media", "review", [
        r"\babc\b", r"abc news", r"new york times", r"washington post",
        r"fox news", r"the guardian", r"usa today", r"associated press",
        r"\breuters\b", r"\bcnn\b", r"\bnbc\b", r"\bcbs\b", r"\bbbc\b",
        r"bloomberg", r"wall street journal", r"axios", r"politico",
        r"consensus of credible reporting", r"credible (news )?reporting",
    ]),
    ("party_official", "review", [
        # Official body for its own nominations — defensible either way;
        # founder adjudicates.
        r"republican party", r"democratic party", r"\b[dr]nc\b",
    ]),
    ("commercial_data", "review", [
        r"fiscal\.ai", r"trading economics", r"polymarket", r"kalshi",
        r"google finance", r"yahoo finance", r"coinmarketcap", r"coingecko",
    ]),
    ("community", "review", [
        r"lm ?arena", r"leaderboard", r"wikipedia",
    ]),
]

# ---------------------------------------------------------------------------
# Subject-matter classification against Appendix A of bulletin 26-0076.
# The bulletin limits offerings to three buckets, each defined ILLUSTRATIVELY
# ("such as ..."), so there is a settled core and a penumbra:
#   §1 "Economic Forecasts: such as contracts based on economic statistics
#       related to the amount of sovereign debt, inflation rates, central bank
#       reserve rates, labor markets, and housing"
#   §1 "Environment Forecasts: such as contracts based on climate indicators
#       related to the average global temperature"
#   §1 "Financial indicators: such as US 500 Forecast Contracts that settle
#       based on the daily settlement price of the CME E-Mini S&P 500 Futures"
# Core matches -> pass. Candidates that match no core pattern -> review with
# reason category_interpretation (the penumbra; e.g. IPO-announcement markets).
# §3 prohibits "elections, political events, or other events of a political
# nature" — a flag that runs INSIDE permitted categories too (e.g. a Fed-chair
# nomination market filed under economics).
# Calibration: IBKR Canada (the first authorized dealer, live via ForecastEx)
# offers only economic + climate indicator contracts — the revealed perimeter
# matches the conservative core reading.
# ---------------------------------------------------------------------------
ECON_CORE = [
    r"inflation", r"\bcpi\b", r"consumer price", r"\bgdp\b", r"recession",
    r"unemployment", r"jobless", r"payroll", r"labor market", r"jobs report",
    r"nonfarm", r"employment situation",
    r"fed(eral)? funds", r"federal reserve", r"interest rate", r"\bfomc\b",
    r"central bank", r"overnight rate", r"rate (decision|cut|hike|change)",
    r"policy rate",
    r"housing (start|price|market)", r"home price", r"case-?shiller",
    r"sovereign debt", r"national debt", r"debt ceiling", r"deficit",
    r"productivity", r"trade (deficit|balance)", r"current account",
    r"retail sales", r"\bppi\b", r"producer price",
]
FIN_CORE = [
    r"s ?& ?p ?500", r"\bspx\b", r"nasdaq( ?100)?", r"dow jones", r"\bdjia\b",
    r"russell ?2000", r"treasury yield", r"10-?year yield", r"\bvix\b",
    r"mortgage rate", r"\bsofr\b",
]
CLIMATE_CORE = [
    r"global (average )?temperature", r"average global temperature",
    r"warmest", r"hottest year", r"climate indicator", r"sea level",
    r"carbon dioxide", r"\bco2\b", r"arctic sea ice",
]
# 26-0215 additions -----------------------------------------------------------
# Measured weather/environment values (bulletin example: "measured rainfall").
# Storm/landfall EVENTS are not indicators and stay in the penumbra.
ENV_MEASURED = [
    r"rainfall", r"precipitation", r"snowfall", r"inches of (rain|snow)",
    r"temperature", r"\bhigh temp", r"\blow temp", r"air quality", r"\baqi\b",
]
# Corporate events the bulletin's examples place OUTSIDE the permitted
# categories ("whether a company will announce an IPO or acquisition",
# "whether a particular employer will terminate employees"). Kept narrow.
NON_INDICATOR_EVENT = [
    r"\bipo\b", r"initial public offering", r"go(es|ing)? public",
    r"\bacqui(re|res|red|ring|sition|sitions)\b", r"\bmergers?\b", r"\bmerge with\b",
    r"terminate employees",
]
# Questions that mention an indicator but settle on something else: a committee's
# membership decision or whether a release happens on time. Not a measured value,
# so held for review rather than passed on the indicator's name. (Found on the
# 2026-12-29 refresh: "Which companies will be added to the S&P 500", "Will the
# CPI in September be released?" passed as core subjects.)
NOT_A_VALUE_REVIEW = [
    r"\b(added to|join|joins|removed from|dropped from)\b.{0,40}(s&p|nasdaq|dow|russell|index)",
    r"\bbe released\b", r"\brelease(d)? (on time|late|delayed)\b", r"\bbe (delayed|postponed)\b",
    r"\b(published|issued|reported) (late|on time)\b",
    r"\b(hold|have|call)s? an? (emergency |unscheduled )?meeting\b", r"\bdeclares? (a |an )?(global )?recession\b",
]
# Subject -> the agency that actually publishes the value. First match wins, so
# order runs specific to general. Used only under a source gate: a contract
# whose NAMED source cannot produce the settling value does not evidence
# "derived from an authoritative source". (Found 2026-12-29: Kalshi's series
# metadata lists the BLS Employment Situation release as the settlement source
# for its mortgage-rate, nominal-GDP and Fed rate-change-count series.)
SUBJECT_PUBLISHER = [
    # a statistic for another country is not published by a US agency
    (r"\b(brazil|china|france|germany|japan|canada|canadian|montreal|toronto|vancouver|india|(?<!new )mexico|italy|spain|eurozone|euro area|uk|united kingdom|russia|argentina|australia|korea|turkey|switzerland|sweden|norway|new zealand|indonesia|south africa)\b",
     r"indec|australian bureau of statistics|rosstat|tuik|statistics (korea|sweden|norway|new zealand|south africa)|ibge|statistics canada|statcan|eurostat|office for national statistics|\bons\b|imf|international monetary|world bank|oecd|national bureau of statistics|insee|destatis|bank of (england|canada|japan)|european central bank|\becb\b"),
    (r"mortgage rate|30-?y(ea)?r (frm|mortgage)", r"freddie mac|mortgage bankers|\bmba\b"),
    (r"trade (deficit|balance|surplus)|retail sales|housing starts|building permits", r"census|bureau of economic analysis|\bbea\b|ft-?900"),
    (r"home prices?|house prices?", r"fhfa|federal housing finance|case-?shiller|s&p (dow jones|corelogic|cotality)|national association of realtors"),
    (r"\bgdp\b|recession", r"bureau of economic analysis|\bbea\b|\bnber\b|national bureau of economic|imf|international monetary|world bank|statistics canada|eurostat|office for national statistics"),
    (r"fed(eral)? funds|federal reserve|\bfomc\b|rate (cut|hike|change|decision)", r"federal reserve|\bfomc\b"),
    (r"\bcpi\b|consumer price|inflation|unemployment|jobless|payroll|nonfarm|productivity|\bppi\b|producer price", r"bureau of labor statistics|\bbls\b|department of labor"),
]


def source_matches_subject(text, sources):
    """True / False when the subject maps to a known publisher; None when it does not."""
    for subj, pub in SUBJECT_PUBLISHER:
        if re.search(subj, text):
            return bool(re.search(pub, sources))
    return None
POLITICAL_FLAG = [
    r"election", r"nominee", r"nomination", r"referendum", r"impeach",
    r"appointed?", r"confirmation", r"cabinet", r"president(ial)?",
    r"senate", r"congress(ional)?", r"parliament", r"prime minister",
    r"political party", r"\bmayor\b", r"governor race",
]

REGIMES = {
    "ciro-26-0215": {
        "name": "CIRO Administrative Bulletin 26-0215 / IDPC Rule 2246(2)",
        "bulletin": "26-0215",
        "bulletin_date": "2026-10-16",
        "open_only": True,             # screen contracts open for trading; finished ones are stamped market_not_open
        "term_from_open": True,        # Section 2 = the contract's own duration (listing to maturity)
        "screen_version": "v2",
        # v2: one stored reading per Kalshi series (screen_series_read.py) decides
        # subject and publisher; the category is only a coarse filter.
        "series_readings": "web/data/series-readings-ciro-26-0215.json",
        "read_categories": ["economics", "financials", "climate", "companies", "crypto"],
        "supersedes": "ciro-26-0076",
        "venues": ["kalshi"],
        "categories": ["economics", "financials", "climate"],
        # crypto stays review-only: a CF Benchmarks rate may be an
        # "authoritative financial-market benchmark", but that is a judgment.
        "review_only_categories": ["crypto"],
        "min_days_to_resolution": 30,
        "env_measured": True,          # Section 1 environmental widening
        "non_indicator_events": True,  # bulletin examples: IPO / acquisition / terminations
        "source_gate": True,           # Section 1 outcome-data requirement
        "buckets": {"economic_forecasts": "economic_indicators",
                    "financial_indicators": "financial_indicators",
                    "environment_forecasts": "environmental_indicators"},
    },
    "ciro-26-0076": {
        "bulletin": "26-0076",
        "bulletin_date": "2026-03-26",
        "screen_version": "v1",
        "superseded_by": "ciro-26-0215",
        "name": "CIRO Administrative Bulletin 26-0076 / IDPC Rule 2246(2)",
        "venues": ["kalshi"],          # CFTC-regulated venue a dealer could route to
        # CM categories forming the CANDIDATE pool for the three Appendix A
        # buckets. crypto is included as REVIEW-ONLY (adjudicated 2026-06-10):
        # not enumerated in §1, but CF-Benchmarks-settled price contracts are
        # structurally identical to CIRO's own CME-settlement example — a
        # category-interpretation question, not a clear fail.
        "categories": ["economics", "financials", "climate"],
        "review_only_categories": ["crypto"],
        "min_days_to_resolution": 30,
    },
}


def parse_dt(s):
    if not s:
        return None
    try:
        return datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except (ValueError, TypeError):
        return None


def classify_source(name):
    """Return (source_class, tier) for a named source; unmatched -> review."""
    if not name:
        return None, None
    low = str(name).lower()
    for cls, tier, patterns in SOURCE_CLASSES:
        for p in patterns:
            if re.search(p, low):
                return cls, tier
    return "unclassified", "review"


def match_any(patterns, text):
    return any(re.search(p, text) for p in patterns)


def classify_subject(m, event, regime=None):
    """Appendix A §1 bucket fit: ('core', bucket) | ('penumbra', None) |
    ('political', None) | ('non_indicator', None)."""
    regime = regime or {}
    text = " ".join([
        str((event or {}).get("question", "")),
        str(m.get("question_raw", "")),
        " ".join((event or {}).get("tags", []) or []),
    ]).lower()
    # Corporate events first: checked BEFORE the core patterns so "IPO on Nasdaq"
    # cannot pass on the word "nasdaq", and before the political flag so a tag
    # like "underwriter-selection" does not turn an IPO question into a review.
    if regime.get("non_indicator_events") and match_any(NON_INDICATOR_EVENT, text):
        return "non_indicator", None
    if match_any(POLITICAL_FLAG, text):
        return "political", None
    # Judged on the contract's own wording where it has one: a generated event
    # title can misstate a ladder ("Will the CPI in September be released?" sat
    # over an ordinary CPI month-over-month ladder).
    own = str(m.get("question_raw") or "").lower() or text
    if regime.get("non_indicator_events") and match_any(NOT_A_VALUE_REVIEW, own):
        return "penumbra", None
    env = CLIMATE_CORE + (ENV_MEASURED if regime.get("env_measured") else [])
    names = regime.get("buckets", {})
    for bucket, pats in (("economic_forecasts", ECON_CORE),
                         ("financial_indicators", FIN_CORE),
                         ("environment_forecasts", env)):
        if match_any(pats, text):
            return "core", names.get(bucket, bucket)
    return "penumbra", None


OPEN_CACHE = ROOT / "web/data/kalshi-open-times.json"
KALSHI_MARKETS = "https://api.elections.kalshi.com/trade-api/v2/markets"


def load_open_times(markets, fetch=True):
    """ticker -> listing time (ISO). Bundles built after 2026-12-29 carry
    open_at; for older rows the venue's public API is asked once and the answer
    cached (a listing time never changes). Network failure is tolerated: a
    contract with no known listing time falls back to time remaining from the
    screen date, the stricter measure."""
    import urllib.request
    cache = {}
    if OPEN_CACHE.exists():
        try:
            cache = json.loads(OPEN_CACHE.read_text())
        except ValueError:
            cache = {}
    need = [m["platform_market_id"] for m in markets
            if m.get("platform_market_id") and not m.get("open_at")
            and m.get("platform_market_id") not in cache]
    if fetch and need:
        got = 0
        for i in range(0, len(need), 100):
            url = KALSHI_MARKETS + "?limit=200&tickers=" + ",".join(need[i:i + 100])
            for attempt in range(4):
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "clearmarket-screen/1.0"})
                    with urllib.request.urlopen(req, timeout=30) as r:
                        for k in json.load(r).get("markets", []):
                            if k.get("open_time"):
                                cache[k["ticker"]] = k["open_time"]
                                got += 1
                    break
                except Exception as e:  # noqa: BLE001 — never block the screen on the network
                    if attempt == 3:
                        print(f"  open-time fetch failed for a batch ({e}); falling back for those", file=sys.stderr)
                    else:
                        time.sleep(2 * (attempt + 1))   # venue rate limit: back off and retry
            time.sleep(0.4)
        OPEN_CACHE.parent.mkdir(parents=True, exist_ok=True)
        OPEN_CACHE.write_text(json.dumps(cache, sort_keys=True))
        print(f"  listing times: fetched {got} of {len(need)} missing ({len(cache)} cached)", file=sys.stderr)
    return cache


def screen_market(m, event, regime, now, open_times=None):
    """Return (status, reasons, bucket). Mechanical fails first; then the
    Appendix A subject test sorts core (pass) from penumbra/political (review).
    Under 26-0076 source class is diligence METADATA only (that bulletin has no
    source term). Under 26-0215 (regime["source_gate"]) Section 1 requires
    outcome data "derived from an authoritative source", so a core subject
    without a named, authoritative-class source is held for review."""
    reasons = []

    if regime.get("open_only") and m.get("status") != "open":
        # finished or halted: nothing a dealer could offer. Stamped, but not
        # counted in the screen's funnel.
        return "not_eligible", ["market_not_open"], None

    cat = (event or {}).get("category")
    if regime.get("_readings") is not None:
        return screen_market_by_series(m, cat, regime, now, open_times)
    review_only = cat in regime.get("review_only_categories", [])

    if m.get("platform") not in regime["venues"]:
        reasons.append("venue_out_of_scope")
    if cat not in regime["categories"] and not review_only:
        reasons.append("category_not_permitted")

    resolve = parse_dt(m.get("resolve_at") or m.get("close_at"))
    if not resolve:
        reasons.append("no_resolution_date")
    else:
        # Section 2 is a floor on the contract's DURATION ("it can't be such a
        # short contract"): measured from listing where the regime says so and
        # the listing time is known; otherwise from the screen date.
        start = now
        if regime.get("term_from_open"):
            opened = parse_dt(m.get("open_at") or (open_times or {}).get(m.get("platform_market_id")))
            if opened:
                if opened.tzinfo is None:          # a naive listing time is read as UTC
                    opened = opened.replace(tzinfo=timezone.utc)
                start = opened
        if resolve < start + timedelta(days=regime["min_days_to_resolution"]):
            reasons.append("under_min_maturity")

    if reasons:
        return "not_eligible", reasons, None

    if review_only:
        # crypto: never pass mechanically — §1 doesn't enumerate it, even
        # where settlement structure mirrors the CME example
        return "review", ["category_not_enumerated_s1"], None

    kind, bucket = classify_subject(m, event, regime)
    if kind == "political":
        return "review", ["political_nature_s3"], None
    if kind == "non_indicator":
        return "not_eligible", ["not_an_indicator_s1"], None
    if kind == "core":
        if regime.get("source_gate"):
            # Section 1 outcome-data term (26-0215). The bucket is kept on the
            # record so a reviewer sees which category the subject matched.
            if m.get("source_commitment") != "named":
                return "review", ["source_not_committed_s1"], bucket
            _, tier = classify_source(m.get("resolution_source"))
            if tier != "pass":
                return "review", ["source_authority_s1"], bucket
            text = (str((event or {}).get("question", "")) + " " + str(m.get("question_raw", ""))).lower()
            # the named source plus the contract's own rules text (the
            # editorial resolution_source_list is too noisy to use here)
            srcs = (str(m.get("resolution_source") or "") + " " +
                    str(m.get("resolution_rules_raw") or "")).lower()
            if source_matches_subject(text, srcs) is False:
                return "review", ["source_mismatch_s1"], bucket
        return "eligible", [], bucket
    return "review", ["category_interpretation_s1"], None


def term_check(m, regime, now, open_times):
    """Section 2. Returns (reason or None, method). Measured from listing where
    the listing time is known, otherwise from the screen date."""
    resolve = parse_dt(m.get("resolve_at") or m.get("close_at"))
    if not resolve:
        return "no_resolution_date", None
    start, method = now, "time_remaining"
    opened = parse_dt(m.get("open_at") or (open_times or {}).get(m.get("platform_market_id")))
    if opened:
        if opened.tzinfo is None:
            opened = opened.replace(tzinfo=timezone.utc)
        start, method = opened, "from_listing"
    if resolve < start + timedelta(days=regime["min_days_to_resolution"]):
        return "under_min_maturity", method
    return None, method


def series_of(m):
    return str(m.get("platform_market_id") or "").split("-")[0]


def screen_market_by_series(m, cat, regime, now, open_times):
    """v2 path: coarse category filter, stored series reading, then the term test."""
    if m.get("platform") not in regime["venues"]:
        return "not_eligible", ["venue_out_of_scope"], None
    r = regime["_readings"].get(series_of(m))
    if r is None:
        if cat not in regime["read_categories"]:
            return "not_eligible", ["category_not_permitted"], None
        term, _ = term_check(m, regime, now, open_times)
        if term:
            return "not_eligible", [term], None
        return "review", ["series_not_yet_read"], None
    if r["status"] == "not_eligible":
        return "not_eligible", [r["reason"]], None
    term, _ = term_check(m, regime, now, open_times)
    if term:
        return "not_eligible", [term], None
    if r["status"] == "eligible":
        bucket = {"weather_measurement": "environmental_indicators", "market_price": "financial_indicators"}.get(
            r["subject_type"], "economic_indicators")
        return "eligible", [], bucket
    return "review", [r["reason"]], None


def reason_definitions(regime):
    """Plain-English legend for the machine reason codes, per regime — mirrored
    in web/src/lib/eligibility.ts REASON_COPY; keep the two in step."""
    b = regime.get("bulletin", "")
    new = bool(regime.get("source_gate"))
    cats = ("economic indicators, environmental indicators, financial indicators" if new
            else "economic forecasts, financial indicators, environment forecasts")
    d = {
        "category_not_permitted": f"Subject falls outside the categories Section 1 of Bulletin {b} Appendix A permits ({cats})"
            + (" or is named as prohibited in Section 3 (sports, entertainment, elections, political events)." if new
               else " — e.g. sports, entertainment, elections."),
        "under_min_maturity": ("The contract's term, from listing to maturity, is under the 30-day minimum (Section 2)." if regime.get("term_from_open")
                               else "Term to maturity is under the 30-day minimum (Section 2)."),
        "market_not_open": "Not open for trading (resolved, closed or halted), so there is nothing to offer. Not counted in the screen's totals.",
        "no_resolution_date": "No parseable resolution date, so the Section 2 term test cannot be evidenced.",
        "category_interpretation_s1": ("Sits in a permitted category but is not clearly an 'indicator' as Section 1 defines it (an objectively measurable value published under an established methodology) — held for a documented judgment."
            if new else "Fits a Section 1 permitted category only under interpretation — Section 1's 'such as' examples are macro statistics and this subject is adjacent rather than enumerated."),
        "category_not_enumerated_s1": "Subject category is not enumerated in Section 1 (currently crypto price contracts) — held for review rather than excluded.",
        "political_nature_s3": "Language suggests political character (Section 3) inside an otherwise permitted category.",
        "venue_out_of_scope": "Venue outside the regime's scope (CIRO terms require CFTC-regulated venues).",
    }
    if regime.get("series_readings"):
        d.update({
            "category_not_permitted": "Kalshi's category for the event and for the series are both outside the categories the screen considers (economic, financial, environmental, company, cryptocurrency).",
            "not_a_published_figure": "The contract settles on an event or a decision (an announcement, product release, public offering, merger, closing), not on a published value as Section 1 defines an indicator.",
            "personal_figure": "The contract settles on a figure about one named person, such as net worth.",
            "single_company_figure": "The contract settles on a figure reported by or about one company. Held for the dealer's judgment on whether this is an economic or financial indicator under Section 1.",
            "crypto_asset_price": "A cryptocurrency price. Section 1 does not name cryptocurrency, so the contract is held for review.",
            "publisher_single_brand_vendor": "The settling value is a data vendor's own proprietary measure. Held for judgment on the Section 1 'authoritative source' requirement.",
            "publisher_company_filing": "The settling value comes from the company's own reports.",
            "publisher_media": "News reports decide the outcome.",
            "publisher_not_named": "The contract's rules text names no publisher, none can be inferred from the subject, and the venue's series record lists none that fits.",
            "subject_not_classified": "The subject is a measured quantity that fits none of the screen's subject types (for example visitor counts or electricity demand).",
            "central_bank_event_not_a_rate": "A central bank event that is not a rate outcome (a vote tally, or whether a meeting is held). Held for review by decision of ClearMarket.",
            "series_not_yet_read": "A new series whose rules text has not yet been read. Held for review until it is.",
        })
    if new:
        d.update({
            "not_an_indicator_s1": "A corporate event (IPO, acquisition, merger, layoffs), which the bulletin's own examples place outside the permitted categories: Section 1 permits contracts on indicators, not on events with an economic or financial connection.",
            "source_not_committed_s1": "Permitted subject, but the contract commits to no named resolution source, so the Section 1 requirement that outcome data be 'derived from an authoritative source' cannot be evidenced from the contract.",
            "source_mismatch_s1": "Permitted subject, but the resolution source the venue names for the contract is not the body that publishes the settling value (e.g. a mortgage-rate contract naming a labour-market release) — the Section 1 'authoritative source' requirement is not evidenced by the venue's own metadata.",
            "source_authority_s1": "Permitted subject with a named resolution source that is not in a class this screen treats as authoritative (government, central bank, official statistics agency, exchange or regulated benchmark) — held for a documented judgment under Section 1.",
        })
    return d


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--regime", default="ciro-26-0215", choices=REGIMES)
    ap.add_argument("--write", action="store_true",
                    help="emit web/data/eligibility-<regime>.json")
    ap.add_argument("--no-fetch", action="store_true",
                    help="do not ask the venue for missing listing times (use cache only)")
    ap.add_argument("--status-from-api", action="store_true",
                    help="take each contract's open/closed status from the live API, not from the data file")
    ap.add_argument("--asof", default=None,
                    help="screen as of this ISO date (default: now UTC)")
    args = ap.parse_args()

    regime = REGIMES[args.regime]
    now = parse_dt(args.asof) or datetime.now(timezone.utc)
    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)

    bundle = json.loads(BUNDLE.read_text())
    events = {e["event_id"]: e for e in bundle["events"]}

    out, stats = {}, Counter()
    review_reasons = Counter()
    penumbra_examples = Counter()
    pass_buckets = Counter()
    pass_diligence = Counter()
    funnel = Counter()

    status_source = "data_file"
    if args.status_from_api:
        # The data file's status goes stale between full refreshes; the live database is
        # kept current by the hourly and daily jobs. A contract the API no longer serves
        # as open or closed has finished.
        try:
            sys.path.insert(0, str(ROOT / "scripts"))
            from emit_sweep_delta import api_status_by_id
            live = api_status_by_id()
            if len(live) < 5000:
                raise RuntimeError(f"the API returned only {len(live)} statuses")
            changed = 0
            for m in bundle["markets"]:
                if m.get("platform") not in regime["venues"]:
                    continue
                new = live.get(m["market_id"], "resolved")
                if new != m.get("status"):
                    m["status"] = new
                    changed += 1
            status_source = "live_api"
            print(f"  status taken from the live API: {changed} contracts differ from the data file")
        except Exception as e:
            print(f"  WARNING: live status unavailable ({e}); using the data file's status", file=sys.stderr)

    readings = None
    if regime.get("series_readings"):
        rp = ROOT / regime["series_readings"]
        if not rp.exists():
            sys.exit(f"screen not run: the series readings file {rp} is missing")
        readings = json.loads(rp.read_text())["series"]
        if len(readings) < 300:
            sys.exit(f"screen not run: the series readings file holds only {len(readings)} series")
        regime["_readings"] = readings

    in_scope = [m for m in bundle["markets"] if m.get("platform") in regime["venues"]]
    open_times = {}
    if regime.get("term_from_open"):
        cand = regime.get("read_categories") or (regime["categories"] + regime.get("review_only_categories", []))
        open_times = load_open_times(
            [m for m in in_scope if m.get("status") == "open"
             and (events.get(m.get("event_id")) or {}).get("category") in cand],
            fetch=not args.no_fetch)
    for m in in_scope:
        ev = events.get(m.get("event_id"))
        status, reasons, bucket = screen_market(m, ev, regime, now, open_times)
        src_cls, _ = classify_source(m.get("resolution_source"))
        out[m["market_id"]] = {
            "regime": args.regime,
            "status": status,
            "reasons": reasons,
            "permitted_category": bucket,
            # diligence metadata (NOT eligibility gates)
            "source_commitment": m.get("source_commitment"),
            "source_class": src_cls,
            "rcg_grade": m.get("resolution_clarity_grade"),
            "screened_at": now.date().isoformat(),
        }
        if readings is not None and reasons[:1] != ["market_not_open"]:
            r = readings.get(series_of(m))
            rec = out[m["market_id"]]
            rec["series"] = series_of(m)
            if r:
                rec.update({
                    "subject_type": r["subject_type"],
                    "publisher": r["publisher"] or None,
                    "publisher_class": r["publisher_class"],
                    "publisher_basis": r["publisher_basis"],
                    "venue_category_event": (ev or {}).get("venue_category") or (ev or {}).get("category"),
                    "venue_category_series": r.get("series_category_raw"),
                    "decided": r.get("decided"),
                })
            rec["term_method"] = term_check(m, regime, now, open_times)[1]
        if reasons[:1] == ["market_not_open"]:
            stats["not_open"] += 1
            continue
        stats[status] += 1
        if status == "eligible":
            pass_buckets[bucket] += 1
            pass_diligence[(m.get("source_commitment"), src_cls)] += 1
        if status == "review":
            review_reasons[reasons[0]] += 1
            if reasons[0] == "category_interpretation_s1":
                penumbra_examples[str((ev or {}).get("question", ""))[:64]] += 1

        # funnel (ordered, first-failure attribution) — derived from the SAME
        # stamped reasons that produce the statuses, so the published cascade
        # composes exactly with the per-market records on every surface
        # (HTML/JSON/CSV). The old version re-tested event category directly,
        # which silently dropped crypto (review-only, not category-failed) at
        # the category gate and made the public numbers irreconcilable.
        rec = out[m["market_id"]]
        first = rec["reasons"][0] if rec["reasons"] else None
        funnel["0_in_scope"] += 1
        if first == "category_not_permitted":
            continue
        funnel["1_category"] += 1
        if first in ("under_min_maturity", "no_resolution_date"):
            continue
        funnel["2_maturity"] += 1
        if first in ("not_an_indicator_s1", "not_a_published_figure", "personal_figure"):
            continue
        funnel["2b_indicator"] += 1
        if rec["status"] == "eligible":
            funnel["3_eligible"] += 1

    print(f"REGIME {args.regime} — {regime['name']}   (as of {now.date()})")
    print(f"  in-scope venue markets:               {funnel['0_in_scope']:>6}")
    print(f"  + candidate category (econ/fin/clim): {funnel['1_category']:>6}")
    print(f"  + >= {regime['min_days_to_resolution']}d maturity:                    {funnel['2_maturity']:>6}")
    print(f"  + Appendix A core subject -> PASS:    {funnel['3_eligible']:>6}")
    print(f"\n  STATUS: eligible {stats['eligible']} / review {stats['review']} / not_eligible {stats['not_eligible']}")
    print(f"\n  ELIGIBLE by bucket: {dict(pass_buckets)}")
    print(f"  REVIEW by reason: {dict(review_reasons)}")
    ne = Counter(r["reasons"][0] for r in out.values() if r["status"] == "not_eligible")
    print(f"  NOT ELIGIBLE by first reason: {dict(ne)}")
    print("\n  DILIGENCE metadata on the ELIGIBLE set (source_commitment, class):")
    for (sc, cls), n in pass_diligence.most_common(10):
        print(f"   {n:>5}  commitment={sc}  class={cls}")
    print("\n  PENUMBRA sample (top distinct events in category_interpretation review):")
    for q, n in penumbra_examples.most_common(15):
        print(f"   {n:>4}  {q}")

    if args.write:
        # Page-ready summary: funnel + clustered review + eligible-set stats.
        # Clusters group the review set into the ~20 actual judgment units.
        CLUSTER_LABELS = [
            ("ipo_announcements", "IPO announcements", [r"\bipo\b"]),
            ("company_metrics", "Company performance metrics",
             [r"users\b", r"subscribers", r"active uniques", r"members\b", r"downloads"]),
            ("commodity_prices", "Commodity price levels",
             [r"crude", r"\boil\b", r"gas(oline)? price", r"natural gas", r"gold price"]),
            ("fx_levels", "FX rate levels", [r"usd/", r"/usd", r"exchange rate"]),
            ("wealth_rankings", "Wealth / rich-list rankings", [r"wealthiest", r"richest"]),
            ("weather_events", "Weather events (vs climate indicators)",
             [r"hurricane", r"storm", r"tornado", r"snow", r"rainfall", r"heat wave",
              r"high temp", r"temperature in "]),
        ]
        clusters = defaultdict(lambda: {"market_count": 0, "events": Counter()})
        for m in bundle["markets"]:
            rec = out.get(m["market_id"])
            if not rec or rec["status"] != "review":
                continue
            ev = events.get(m.get("event_id")) or {}
            q = str(ev.get("question", "?"))
            reason = rec["reasons"][0]
            if readings is not None:
                key = reason
                label = {"single_company_figure": "Single-company figures", "crypto_asset_price": "Cryptocurrency prices",
                         "publisher_single_brand_vendor": "Single-brand vendor measures", "publisher_not_named": "No publisher named",
                         "subject_not_classified": "Subject not classified", "central_bank_event_not_a_rate": "Central bank events that are not rates",
                         "series_not_yet_read": "New series not yet read", "publisher_company_filing": "Company's own filing",
                         "publisher_media": "Media as the source"}.get(reason, reason)
                q = str((readings.get(series_of(m)) or {}).get("title") or q)
            elif reason == "source_not_committed_s1":
                key, label = "source_not_committed", "Permitted subject, no committed resolution source (Section 1 outcome data)"
            elif reason == "source_mismatch_s1":
                key, label = "source_mismatch", "Permitted subject, named source does not publish the settling value (Section 1 outcome data)"
            elif reason == "source_authority_s1":
                key, label = "source_authority", "Permitted subject, named source not in an authoritative class (Section 1 outcome data)"
            elif reason == "category_not_enumerated_s1":
                key, label = "crypto_prices", "Crypto price contracts (category not enumerated in Section 1)"
            elif reason == "political_nature_s3":
                key, label = "political_language", "Political-language flags (Section 3 echo, in-category)"
            else:
                key, label = "other_interpretation", "Other Section 1 interpretation questions"
                low = q.lower()
                for k, lbl, pats in CLUSTER_LABELS:
                    if any(re.search(p, low) for p in pats):
                        key, label = k, lbl
                        break
            rec["cluster"] = key  # per-market cluster key for the /screens/ page
            c = clusters[key]
            c["label"] = label
            c["reason"] = reason
            c["market_count"] += 1
            c["events"][q] += 1

        cluster_list = sorted(
            ({"key": k, "label": v["label"], "reason": v["reason"],
              "market_count": v["market_count"],
              "example_events": [q for q, _ in v["events"].most_common(5)],
              "event_count": len(v["events"])}
             for k, v in clusters.items()),
            key=lambda c: -c["market_count"])

        summary = {
            "regime": args.regime,
            "regime_name": regime["name"],
            "screen_version": regime.get("screen_version", "v1"),
            "bulletin": regime.get("bulletin"),
            "bulletin_date": regime.get("bulletin_date"),
            "supersedes": regime.get("supersedes"),
            "superseded_by": regime.get("superseded_by"),
            "screened_at": now.date().isoformat(),
            "status_source": status_source,
            "venue": regime["venues"][0],
            "funnel": {
                "in_scope": funnel["0_in_scope"],
                "candidate_category": funnel["1_category"],
                "min_maturity": funnel["2_maturity"],
                "indicator": funnel["2b_indicator"],
                "eligible": stats["eligible"],
                "review": stats["review"],
                "not_eligible": stats["not_eligible"],
                "not_open": stats["not_open"],
            },
            "eligible_categories": dict(pass_buckets),
            # Plain-English legend for the machine reason codes — mirrored in
            # web/src/lib/eligibility.ts REASON_COPY; keep the two in step.
            "reason_definitions": reason_definitions(regime),
            "eligible_no_committed_source": sum(
                n for (sc, _), n in pass_diligence.items() if sc != "named"),
            "review_reasons": dict(review_reasons),
            "review_clusters": cluster_list,
        }
        dest = ROOT / f"web/data/eligibility-{args.regime}.json"
        dest.write_text(json.dumps(out, indent=0, sort_keys=True))
        print(f"\n  wrote {dest} ({len(out)} markets)")

        if readings is not None:
            # One row per series: the unit a compliance officer reviews and a dealer overrides.
            by_series = defaultdict(Counter)
            for m in in_scope:
                rec = out[m["market_id"]]
                if rec["reasons"][:1] == ["market_not_open"]:
                    continue
                by_series[series_of(m)][rec["status"]] += 1
            rows = []
            for tick, c in by_series.items():
                r = readings.get(tick)
                if not r:
                    continue
                rows.append({
                    "series": tick, "title": r["title"], "series_status": r["status"], "reason": r["reason"] if r["status"] != "eligible" else "",
                    "subject_type": r["subject_type"], "publisher": r["publisher"], "publisher_class": r["publisher_class"],
                    "publisher_basis": r["publisher_basis"], "explanation": r["why"],
                    "venue_category_series": r.get("series_category_raw"), "example_contract": r["example_ticker"],
                    "decided_by": (r.get("decided") or {}).get("by", ""), "decided_on": (r.get("decided") or {}).get("on", ""),
                    "open_eligible": c["eligible"], "open_review": c["review"], "open_not_eligible": c["not_eligible"],
                })
            rank = {"review": 0, "eligible": 1, "not_eligible": 2}
            rows.sort(key=lambda x: (rank[x["series_status"]], x["reason"], -(x["open_review"] + x["open_eligible"]), x["series"]))
            serdest = ROOT / f"web/data/eligibility-{args.regime}-series.json"
            serdest.write_text(json.dumps(rows, indent=0))
            print(f"  wrote {serdest} ({len(rows)} series)")

        sdest = ROOT / f"web/data/eligibility-{args.regime}-summary.json"
        sdest.write_text(json.dumps(summary, indent=2))
        print(f"  wrote {sdest} ({len(cluster_list)} review clusters)")


if __name__ == "__main__":
    main()
