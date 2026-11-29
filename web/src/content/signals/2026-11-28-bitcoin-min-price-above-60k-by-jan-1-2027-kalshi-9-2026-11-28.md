---
signal_id: "CMSIG2026112808"
signal_slug: "bitcoin-min-price-above-60k-by-jan-1-2027-kalshi-9-2026-11-28"
headline: "Bitcoin min price above $60K by Jan 1, 2027: Kalshi 9%"
semantic_title: "Bitcoin holding above $60K by January 1 stays a long shot"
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
  current_price: 0.09
  volume_24h_usd: 68.55
  arbitration_model: "kalshi_staff"
  resolution_source: "CF Benchmarks"
  resolves_at: "2027-01-31T05:00:00Z"
bullets:
  - "Kalshi puts just 9% on Bitcoin's minimum price staying above $60,000 through January 1, 2027, via CF Benchmarks resolution."
  - "Bitcoin trading near $59,500 as of this week places it below the $60K threshold the contract requires, consistent with the low 9% probability."
  - "Record November ETF outflows of $5.39 billion and persistent institutional selling described across multiple stories align with the market's bearish minimum-price read."
  - "The Trump National Bitcoin Reserve contract on Kalshi sits at 3%, meaning no near-term policy catalyst is priced in that could support a sustained move above $60K."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Bitcoin slipped back below $60,000 after a rally above $64,000, with November spot ETF outflows reaching a record $5.39 billion and sentiment at multi-year lows."
    publisher: "Lawrence Mondal"
    published_at: "2026-11-28T05:40:45.000Z"
    source_url: "https://crypto.news/bitcoin-60k-binance-sec-tokenized-stocks-weekly-recap/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Lawrence Mondal"
        source_url: "https://crypto.news/bitcoin-60k-binance-sec-tokenized-stocks-weekly-recap/"
        retrieved_at: "2026-11-29T07:47:42+00:00"
  - type: "pm_response"
    notes: "Kalshi contract at 9% resolved via CF Benchmarks; current spot price near $59,500 is below the threshold, making a YES resolution dependent on a sustained recovery in days."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Lawrence Mondal: Bitcoin below $60K, Binance reopens withdrawals | Weekly recap"
    url: "https://crypto.news/bitcoin-60k-binance-sec-tokenized-stocks-weekly-recap/"
    published_at: "2026-11-28T05:40:45.000Z"
    retrieved_at: "2026-11-29T07:47:42+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
