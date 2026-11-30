---
signal_id: "CMSIG2026112806"
signal_slug: "bitcoin-min-price-above-60k-by-jan-1-kalshi-8-2026-11-28"
headline: "Bitcoin min price above $60K by Jan 1: Kalshi 8%"
semantic_title: "Bitcoin minimum price near $60K by January 1 holds under 25 percent"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-11-28T05:40:45.000Z"
event_id: "CM-EVT-NHW1YL14S9"
event_slug: "kxbtcminy-27jan01"
event_question: "Bitcoin minimum price, January 1, 2027"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXBTCMINY-27JAN01-40000.00"
  question_raw: "Will Bitcoin be below $40000.00 by Jan 1, 2027 at 12:00am ET?"
  current_price: 0.08
  volume_24h_usd: 1573.85
  arbitration_model: "kalshi_staff"
  resolution_source: "CF Benchmarks"
  resolves_at: "2027-01-31T05:00:00Z"
bullets:
  - "The Kalshi contract puts only 8% odds on Bitcoin's minimum price staying at or above $60,000 through January 1, 2027."
  - "Bitcoin is trading near $59,000-$60,000 with record monthly ETF outflows of $5.39 billion; the 8% price is consistent with the bearish near-term structure."
  - "The Nasdaq-100 prediction market ladder implies a year-end level in the 27,000-28,000 range, suggesting broader risk-asset headwinds that could weigh on crypto into year-end."
  - "Resolves via CF Benchmarks; the minimum price metric means any single close below $60,000 before January 1 would settle the contract NO."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Bitcoin slipped below $60,000 after a rally to $64,000, with US spot Bitcoin ETFs recording their worst month since launch with over $5 billion in outflows through November."
    publisher: "Lawrence Mondal"
    published_at: "2026-11-28T05:40:45.000Z"
    source_url: "https://crypto.news/bitcoin-60k-binance-sec-tokenized-stocks-weekly-recap/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Lawrence Mondal"
        source_url: "https://crypto.news/bitcoin-60k-binance-sec-tokenized-stocks-weekly-recap/"
        retrieved_at: "2026-11-30T07:47:58+00:00"
  - type: "pm_response"
    notes: "Kalshi at 8% reflects the minimum-price resolution mechanic, which is especially punishing given Bitcoin's current proximity to the $60,000 threshold."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Lawrence Mondal: Bitcoin below $60K, Binance reopens withdrawals | Weekly recap"
    url: "https://crypto.news/bitcoin-60k-binance-sec-tokenized-stocks-weekly-recap/"
    published_at: "2026-11-28T05:40:45.000Z"
    retrieved_at: "2026-11-30T07:47:58+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
