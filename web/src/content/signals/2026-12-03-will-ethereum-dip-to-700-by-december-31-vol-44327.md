---
signal_id: "CMSIG20261203VS00"
signal_slug: "will-ethereum-dip-to-700-by-december-31-vol-44327"
headline: "ETH $700 by Dec 31: 1% on near-half all-time vol"
semantic_title: "Traders pile into the $700 ETH crash bet, odds stay near zero"
telemetry: "1% · $44K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-03T07:48:20+00:00"
event_id: "CM-EVT-DSZVH8N0R8"
event_slug: "what-price-will-ethereum-hit-before-2027"
event_question: "What price will Ethereum reach by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x9edfa758bc6a6c5885119173a76bfde542641a870b747af43f0103f231e14f67"
  question_raw: "Will Ethereum dip to $700 by December 31, 2026?"
  current_price: 0.014
  volume_24h_usd: 44327.474148
  volume_cumulative_usd: 89802.423133
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-01T05:00:00Z"
bullets:
  - "Market prices a $700 Ethereum floor by year-end at just 1%, a near-certain 'no.'"
  - "24h volume of $44K is 49% of all-time handle, a massive one-day concentration on a tail bet."
  - "Fresh activity on a deep-crash contract this close to expiry suggests hedgers or speculative punters stress-testing downside."
  - "Resolves December 31, 2026, 28 days remain for ETH to shed roughly 80%+ from current levels."
atomic_claims:
  - type: "volume_anomaly"
    provenance: "24h + cumulative volume direct from polymarket API; intensity = 24h/cumulative (derived)"
    field_provenance:
      volume_24h_usd:
        tier: "direct"
        method: "polymarket_api"
      intensity:
        tier: "derived"
        method: "arithmetic"
        inputs: ["volume_24h_usd", "volume_cumulative_usd"]
    liquidity_context:
      poly_vol_24h_usd: 44327.474148
sources:
  - label: "ClearMarket market record: What price will Ethereum reach by 2026?"
    url: "https://clearmarket.fyi/events/what-price-will-ethereum-hit-before-2027"
    retrieved_at: "2026-12-03T07:48:20+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A near-50% all-time volume flush into a 1% tail contract signals a desk should note either cheap disaster-hedge demand or speculative noise around year-end crypto positioning.
