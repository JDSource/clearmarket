---
signal_id: "CMSIG20270102VS00"
signal_slug: "cuban-regime-falls-by-january-31-2027-vol-682910"
headline: "Cuba regime falls by Jan 31: 2% on $683K surge"
semantic_title: "Cuban regime collapse by Jan 31 stays a long shot"
telemetry: "2% · $683K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-02T07:48:39+00:00"
event_id: "CM-EVT-K00J14V385"
event_slug: "cuban-regime-falls-in-2026"
event_question: "Cuban regime falls by...?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x1fa24fd286372c6889fe66b5f341c817c5bbca15ee59c01f6940bd9874e6c532"
  question_raw: "Cuban regime falls by January 31, 2027?"
  current_price: 0.024
  volume_24h_usd: 682910.71547
  volume_cumulative_usd: 1117165.240384
  arbitration_model: "uma_oracle"
  resolves_at: "2027-02-01T04:59:00Z"
bullets:
  - "Polymarket prices Cuban regime collapse at 2%, near-certain 'no' within 29 days."
  - "24h volume of $683K is 61% of all-time, signaling rare concentrated attention on this contract."
  - "Surge likely tracks Cuba's ongoing humanitarian crisis and regional instability chatter entering 2027."
  - "Resolves January 31, 2027, extreme time compression makes the 2% print defensible."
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
      poly_vol_24h_usd: 682910.71547
sources:
  - label: "ClearMarket market record: Cuban regime falls by...?"
    url: "https://clearmarket.fyi/events/cuban-regime-falls-in-2026"
    retrieved_at: "2027-01-02T07:48:39+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 61% all-time volume flush into a 2% contract signals desks are actively stress-testing tail risk on Cuban regime stability rather than expressing any base-case view.
