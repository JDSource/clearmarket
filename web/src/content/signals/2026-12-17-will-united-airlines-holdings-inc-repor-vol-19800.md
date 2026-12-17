---
signal_id: "CMSIG20261217VS03"
signal_slug: "will-united-airlines-holdings-inc-repor-vol-19800"
headline: "United Airlines 178M pax: 99% on $20K inflow"
semantic_title: "United Airlines passenger count stays a near-lock above 178M"
telemetry: "99% · $20K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-17T07:48:30+00:00"
event_id: "CM-EVT-XL3H4QDNB2"
event_slug: "kxuala-28janpax"
event_question: "United Airlines passenger count, January 2028"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXUALA-28JANPAX-178000000"
  question_raw: "Will United Airlines Holdings Inc. report Above 178 million passengers flown in 2026?"
  current_price: 0.99
  volume_24h_usd: 19800.0
  volume_cumulative_usd: 35149.04
  arbitration_model: "kalshi_staff"
  resolves_at: "2028-03-31T05:00:00Z"
bullets:
  - "Kalshi prices a 99% probability United Airlines Holdings reports above 178 million passengers flown."
  - "$19.8K in 24h volume, 56% of all-time handle, the heaviest single-day share on this contract."
  - "Surge likely reflects year-end earnings positioning as Q4 figures approach finalization."
  - "Contract resolves on United's official full-year passenger traffic disclosure."
atomic_claims:
  - type: "volume_anomaly"
    provenance: "24h + cumulative volume direct from kalshi API; intensity = 24h/cumulative (derived)"
    field_provenance:
      volume_24h_usd:
        tier: "direct"
        method: "kalshi_api"
      intensity:
        tier: "derived"
        method: "arithmetic"
        inputs: ["volume_24h_usd", "volume_cumulative_usd"]
    liquidity_context:
      kalshi_vol_24h_usd: 19800.0
sources:
  - label: "ClearMarket market record: United Airlines passenger count, January 2028"
    url: "https://clearmarket.fyi/events/kxuala-28janpax"
    retrieved_at: "2026-12-17T07:48:30+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A desk should treat this as a near-resolved event with volume driven by yield-seekers closing out the last basis points of edge before the reporting date.
