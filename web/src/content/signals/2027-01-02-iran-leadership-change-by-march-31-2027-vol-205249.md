---
signal_id: "CMSIG20270102VS03"
signal_slug: "iran-leadership-change-by-march-31-2027-vol-205249"
headline: "Iran change by Mar 31: 79% on $205K volume"
semantic_title: "Traders back Iran leadership change landing by March at 79%"
telemetry: "79% · $205K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-02T07:48:39+00:00"
event_id: "CM-EVT-TYRP27H901"
event_slug: "iran-leadership-change-by"
event_question: "Iran leadership change by...?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x8e1c27766db6b5ca1e6645a5ce810c2d61862a6abda07eaa9f0a1f4d25108c70"
  question_raw: "Iran leadership change by March 31, 2027?"
  current_price: 0.79
  volume_24h_usd: 205249.881806
  volume_cumulative_usd: 304941.3929
  arbitration_model: "uma_oracle"
  resolves_at: "2027-04-01T03:59:00Z"
bullets:
  - "Polymarket prices Iran leadership change by March 31, 2027 at 79%, only a 5-point discount to the full-year contract."
  - "24h volume of $205K is 67% of all-time, showing the Q1 contract is absorbing meaningful fresh flow."
  - "Tight spread between March (79%) and December (84%) implies market sees the event as front-loaded in probability."
  - "Resolves March 31, 2027."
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
      poly_vol_24h_usd: 205249.881806
sources:
  - label: "ClearMarket market record: Iran leadership change by...?"
    url: "https://clearmarket.fyi/events/iran-leadership-change-by"
    retrieved_at: "2027-01-02T07:48:39+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

The compressed probability gap between the Q1 and year-end contracts, combined with heavy Q1 volume, signals desks are pricing the Iran leadership event as more likely imminent than deferred, a meaningful term-structure signal.
