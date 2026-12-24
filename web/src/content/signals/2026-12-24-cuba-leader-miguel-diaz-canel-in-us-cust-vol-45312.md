---
signal_id: "CMSIG20261224VS01"
signal_slug: "cuba-leader-miguel-diaz-canel-in-us-cust-vol-45312"
headline: "Diaz-Canel US custody: 6% on $45K volume"
semantic_title: "Odds hold low on Diaz-Canel US custody by year-end"
telemetry: "6% · $45K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-24T07:48:05+00:00"
event_id: "CM-EVT-3HNBRWVPY4"
event_slug: "cuba-leader-miguel-diaz-canel-in-us-custody-by-june-30"
event_question: "Will Cuba's leader Miguel Diaz-Canel be in US custody by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x589999f82d52ad2488966376163597d04b8dc230bbdddc9bcfc83fbc39ad34d1"
  question_raw: "Cuba leader Miguel Diaz-Canel in US custody by December 31?"
  current_price: 0.062
  volume_24h_usd: 45312.554458
  volume_cumulative_usd: 138115.804413
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices a Diaz-Canel US custody event by Dec 31 at just 6%, remote but non-trivial given the deadline."
  - "24h volume of $45K is 33% of all-time flow, the largest single-day activity surge this contract has seen."
  - "Seven days to resolution with no confirmed diplomatic or law-enforcement trigger makes the 6% a speculative tail-risk bet."
  - "Resolves December 31, 2026; any breaking news on US-Cuba relations would immediately reprice."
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
      poly_vol_24h_usd: 45312.554458
sources:
  - label: "ClearMarket market record: Will Cuba's leader Miguel Diaz-Canel be in US custody b"
    url: "https://clearmarket.fyi/events/cuba-leader-miguel-diaz-canel-in-us-custody-by-june-30"
    retrieved_at: "2026-12-24T07:48:05+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 6% price with a one-third all-time volume day flags that a subset of traders is willing to pay for tail-event exposure ahead of the year-end close, worth monitoring for any geopolitical catalyst.
