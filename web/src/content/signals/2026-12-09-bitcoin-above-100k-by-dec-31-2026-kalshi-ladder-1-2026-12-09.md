---
signal_id: "CMSIG2026120908"
signal_slug: "bitcoin-above-100k-by-dec-31-2026-kalshi-ladder-1-2026-12-09"
headline: "Bitcoin above $100K by Dec 31, 2026: Kalshi ladder 1%"
semantic_title: "Bitcoin above $100K by year-end stays near zero odds"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-09T13:02:58.000Z"
event_id: "CM-EVT-0MWN62PNG9"
event_slug: "kxbtcmaxy-26dec31"
event_question: "Bitcoin price by December 31, 2026"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXBTCMAXY-26DEC31-99999.99"
  question_raw: "Will Bitcoin be above $99,999.99 by Dec 31, 2026 at 11:59 PM ET?"
  current_price: 0.01
  volume_24h_usd: 6.26
  arbitration_model: "kalshi_staff"
  resolution_source: "CF Benchmarks"
  resolves_at: "2027-01-31T04:59:00Z"
bullets:
  - "Kalshi ladder puts 1% or less on Bitcoin exceeding $100,000 at any strike from $100K through $200K by December 31, 2026."
  - "The 401(k) crypto news drove a Bitcoin rally to near $50,000, but the market prices essentially zero chance of a doubling to six figures before year-end."
  - "The Fed's December 9 rate hike and signal of further increases represent a macro headwind consistent with the low Bitcoin price ceiling the market is pricing."
  - "Kalshi resolves via CF Benchmarks pricing; the ladder distribution shows the market-implied ceiling firmly below $100,000 at current pricing."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "The Labor Department opened the door for crypto funds in 401(k) plans, with Bitcoin rallying alongside two days of ETF inflows before slipping back near $50,000 after the Fed rate hike."
    publisher: "Tyler Warner"
    published_at: "2026-12-09T13:02:58.000Z"
    source_url: "https://decrypt.co/384863/morning-minute-labor-department-opens-the-401k-door-to-crypto"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Tyler Warner"
        source_url: "https://decrypt.co/384863/morning-minute-labor-department-opens-the-401k-door-to-crypto"
        retrieved_at: "2026-12-10T07:47:38+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder is the venue; the entire distribution from $100K to $200K sits at 1-2%, reflecting near-universal consensus that Bitcoin will not double from $50K before year-end."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Tyler Warner: Morning Minute: Labor Department Opens the 401(k) Door to Crypto - Dec"
    url: "https://decrypt.co/384863/morning-minute-labor-department-opens-the-401k-door-to-crypto"
    published_at: "2026-12-09T13:02:58.000Z"
    retrieved_at: "2026-12-10T07:47:38+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
