---
signal_id: "CMSIG20261231VS03"
signal_slug: "miguel-d-az-canel-out-as-leader-of-cuba-vol-51697"
headline: "Díaz-Canel out by Jan 31: 16% on $52K surge"
semantic_title: "Traders back Díaz-Canel exit odds through a volume push"
telemetry: "16% · $52K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-31T07:48:32+00:00"
event_id: "CM-EVT-Y2J6FV0VH3"
event_slug: "miguel-daz-canel-out-as-leader-of-cuba-by-june-30"
event_question: "Will Miguel Díaz-Canel be out as leader of Cuba by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x4780145bd8b579906f94c4e06cc40229bfdfb20761b332d32602b9bf018f18ff"
  question_raw: "Miguel Díaz-Canel out as leader of Cuba by January 31, 2027?"
  current_price: 0.16
  volume_24h_usd: 51697.012804
  volume_cumulative_usd: 139223.132586
  arbitration_model: "uma_oracle"
  resolves_at: "2027-02-01T04:59:00Z"
bullets:
  - "Polymarket prices Díaz-Canel's removal by Jan 31, 2027 at 16%, a meaningful but minority probability."
  - "$52K in 24h volume equals 37% of all-time, a substantial one-session concentration."
  - "Cuba's deepening economic crisis and succession speculation likely pulling fresh capital into the contract."
  - "Resolves Jan 31, 2027 on verified leadership change."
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
      poly_vol_24h_usd: 51697.012804
sources:
  - label: "ClearMarket market record: Will Miguel Díaz-Canel be out as leader of Cuba by 2026"
    url: "https://clearmarket.fyi/events/miguel-daz-canel-out-as-leader-of-cuba-by-june-30"
    retrieved_at: "2026-12-31T07:48:32+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 16% price with 37% of lifetime volume arriving in one session suggests the market is actively repricing Cuban political risk, desks with Caribbean or EM sovereign exposure should flag this as an early warning indicator.
