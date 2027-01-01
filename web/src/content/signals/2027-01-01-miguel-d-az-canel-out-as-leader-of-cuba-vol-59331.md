---
signal_id: "CMSIG20270101VS03"
signal_slug: "miguel-d-az-canel-out-as-leader-of-cuba-vol-59331"
headline: "Díaz-Canel out by Jan 31: 12% on $59K volume"
semantic_title: "Fresh volume tests low odds on Díaz-Canel exit by Jan 31"
telemetry: "12% · $59K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-01T07:48:22+00:00"
event_id: "CM-EVT-Y2J6FV0VH3"
event_slug: "miguel-daz-canel-out-as-leader-of-cuba-by-june-30"
event_question: "Will Miguel Díaz-Canel be out as leader of Cuba by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x4780145bd8b579906f94c4e06cc40229bfdfb20761b332d32602b9bf018f18ff"
  question_raw: "Miguel Díaz-Canel out as leader of Cuba by January 31, 2027?"
  current_price: 0.12
  volume_24h_usd: 59331.108207
  volume_cumulative_usd: 198554.240793
  arbitration_model: "uma_oracle"
  resolves_at: "2027-02-01T04:59:00Z"
bullets:
  - "Market prices 12%, meaningful but still minority odds on a leadership change in under 31 days."
  - "24h volume of $59K is 30% of all-time handle, a notable single-day concentration for a Cuba-focused contract."
  - "Simultaneous spike with Cuban regime contract (Spike 6) suggests coordinated attention to Cuba risk at year-start."
  - "Resolves January 31, 2027, tight window keeps probability anchored low absent a hard catalyst."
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
      poly_vol_24h_usd: 59331.108207
sources:
  - label: "ClearMarket market record: Will Miguel Díaz-Canel be out as leader of Cuba by 2026"
    url: "https://clearmarket.fyi/events/miguel-daz-canel-out-as-leader-of-cuba-by-june-30"
    retrieved_at: "2027-01-01T07:48:22+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A desk should pair this with the Cuban regime contract; parallel volume surges across both Cuba markets on January 1 signal that fresh geopolitical information or rumors are circulating about Havana.
