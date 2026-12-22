---
signal_id: "CMSIG20261222VS02"
signal_slug: "will-ai-chip-export-licensing-become-law-vol-19201"
headline: "AI-chip export licensing law: 24% on $19K inflow"
semantic_title: "AI-chip export licensing stays a long shot at 24% by year-end"
telemetry: "24% · $19K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-22T07:47:52+00:00"
event_id: "CM-EVT-L4XLBWP2Z8"
event_slug: "which-bills-will-become-law-in-2026"
event_question: "Which bills will become law in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xc2a2b9fb879765ecec9e738cb07ce913c379449d6b046e50bce4f9625ddd2e30"
  question_raw: "Will AI-chip export licensing become law this year?"
  current_price: 0.238
  volume_24h_usd: 19201.821996
  volume_cumulative_usd: 70155.797427
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices a 24% probability AI-chip export licensing becomes law in 2026."
  - "24h volume of $19K is 27% of all-time, showing renewed attention into a dormant contract."
  - "Pricing near 25% but not through it suggests the market is not treating passage as a base case."
  - "Resolution end-of-year; parallel movement with the chip security contract implies correlated legislative risk."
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
      poly_vol_24h_usd: 19201.821996
sources:
  - label: "ClearMarket market record: Which bills will become law in 2026?"
    url: "https://clearmarket.fyi/events/which-bills-will-become-law-in-2026"
    retrieved_at: "2026-12-22T07:47:52+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

The near-identical pricing and simultaneous volume surge across both chip-related legislative contracts flag a correlated repricing event, likely a single news catalyst on semiconductor trade policy, worth monitoring for spillover into AI hardware equity positioning.
