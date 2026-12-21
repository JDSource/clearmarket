---
signal_id: "CMSIG20261221VS01"
signal_slug: "will-ai-chip-export-licensing-become-law-vol-12822"
headline: "AI-chip export licensing: 39% on $12K volume spike"
semantic_title: "AI-chip export licensing law backed at 39% in year-end push"
telemetry: "39% · $13K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-21T07:47:42+00:00"
event_id: "CM-EVT-L4XLBWP2Z8"
event_slug: "which-bills-will-become-law-in-2026"
event_question: "Which bills will become law in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xc2a2b9fb879765ecec9e738cb07ce913c379449d6b046e50bce4f9625ddd2e30"
  question_raw: "Will AI-chip export licensing become law this year?"
  current_price: 0.386
  volume_24h_usd: 12822.440262
  volume_cumulative_usd: 50953.975431
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Odds sit at 39%, below even, implying the market leans against passage before the year closes."
  - "Polymarket saw $12,822 trade in 24h, equal to 25% of the contract's full all-time volume."
  - "Parallel activity on the related export-control security contract suggests coordinated attention on chip-law outcomes this week."
  - "Contract resolves on whether AI-chip export licensing legislation is signed into law by Dec 31, 2026."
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
      poly_vol_24h_usd: 12822.440262
sources:
  - label: "ClearMarket market record: Which bills will become law in 2026?"
    url: "https://clearmarket.fyi/events/which-bills-will-become-law-in-2026"
    retrieved_at: "2026-12-21T07:47:42+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Fresh volume on a below-50% AI-chip licensing contract, running in tandem with a sister market, suggests desks are hedging across both semiconductor legislative tracks simultaneously as the session closes.
