---
signal_id: "CMSIG20261227VS00"
signal_slug: "will-ai-chip-export-licensing-become-law-vol-58053"
headline: "AI-chip export law: 13% on $58K late surge"
semantic_title: "AI-chip export licensing law by year-end stays a long shot"
telemetry: "13% · $58K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-27T07:47:43+00:00"
event_id: "CM-EVT-L4XLBWP2Z8"
event_slug: "which-bills-will-become-law-in-2026"
event_question: "Which bills will become law in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xc2a2b9fb879765ecec9e738cb07ce913c379449d6b046e50bce4f9625ddd2e30"
  question_raw: "Will AI-chip export licensing become law this year?"
  current_price: 0.134
  volume_24h_usd: 58053.368175
  volume_cumulative_usd: 170371.400965
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Market prices only 13% chance Congress passes AI-chip export licensing before Dec 31."
  - "34% of all-time volume, $58K, hit in the last 24 hours, a sharp late-year flush."
  - "Year-end deadline looms in days; volume spike suggests traders repositioning into final close."
  - "Contract resolves on whether legislation clears into law by Dec 31, 2026."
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
      poly_vol_24h_usd: 58053.368175
sources:
  - label: "ClearMarket market record: Which bills will become law in 2026?"
    url: "https://clearmarket.fyi/events/which-bills-will-become-law-in-2026"
    retrieved_at: "2026-12-27T07:47:43+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A one-third-of-lifetime volume burst at 13% with under a week to resolution signals desks are actively closing or hedging tech-policy exposure into year-end, not chasing an upset, conviction is on the 'No' side.
