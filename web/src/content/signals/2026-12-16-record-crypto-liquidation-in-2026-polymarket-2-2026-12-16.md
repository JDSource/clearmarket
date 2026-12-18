---
signal_id: "CMSIG2026121608"
signal_slug: "record-crypto-liquidation-in-2026-polymarket-2-2026-12-16"
headline: "Record crypto liquidation in 2026: Polymarket 2%"
semantic_title: "Record crypto liquidation event in 2026 stays a long shot at 2%"
telemetry: "Polymarket 2%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-16T17:28:10.000Z"
event_id: "CM-EVT-V55KP87122"
event_slug: "record-crypto-liquidation-in-2026"
event_question: "Will there be a record crypto liquidation in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x8aea4707af4ca2b029db4143bb020f0c8bf95d2c0d088186009471fb588f2f4a"
  question_raw: "Record crypto liquidation in 2026?"
  current_price: 0.016
  volume_24h_usd: 10.75
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-01T05:00:00Z"
bullets:
  - "Polymarket contract on a record crypto liquidation occurring in 2026 prices at 2%, a long shot even as Bitcoin posts its worst Q4."
  - "The 2% price implies markets distinguish between a large drawdown, already occurring, and a single-event liquidation cascade that would set an all-time record."
  - "Companion Polymarket contract on stablecoins reaching $500 billion in market capitalization before 2027 sits at 0%, consistent with a broad crypto market contraction narrative."
  - "Polymarket resolves via UMA oracle; the resolution mechanic will likely require a verifiable single-session liquidation figure exceeding the prior all-time record to pay out."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Bitcoin is on track for its worst Q4 performance on record with over 50% losses year-to-date and $7 billion in ETF outflows."
    publisher: "Alex O'Donnell"
    published_at: "2026-12-16T17:28:10.000Z"
    source_url: "https://coinmarketcap.com/academy/article/crypto-news-today-dec-16-2026"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Alex O'Donnell"
        source_url: "https://coinmarketcap.com/academy/article/crypto-news-today-dec-16-2026"
        retrieved_at: "2026-12-18T07:47:30+00:00"
  - type: "pm_response"
    notes: "Polymarket resolves via UMA oracle; the 2% price reflects that a 50% drawdown, while severe, has not triggered the specific liquidation record threshold the contract requires."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Alex O'Donnell: Crypto News Today: Bitcoin Eyes Worst Q4, BoE Caps Stablecoins | CoinM"
    url: "https://coinmarketcap.com/academy/article/crypto-news-today-dec-16-2026"
    published_at: "2026-12-16T17:28:10.000Z"
    retrieved_at: "2026-12-18T07:47:30+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
