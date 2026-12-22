---
signal_id: "CMSIG20261222VS00"
signal_slug: "will-credit-card-routing-competition-bec-vol-10131"
headline: "Credit-card routing law: 0% on $10K volume surge"
semantic_title: "Credit-card routing bill odds stay at zero late in session"
telemetry: "0% · $10K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-22T07:47:52+00:00"
event_id: "CM-EVT-L4XLBWP2Z8"
event_slug: "which-bills-will-become-law-in-2026"
event_question: "Which bills will become law in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x053bf7376cedbf4dc0b58dfcc164c7242e9f55b0b55072845f6a8bdd27c00a51"
  question_raw: "Will Credit-card routing competition become law this year?"
  current_price: 0.001
  volume_24h_usd: 10131.198
  volume_cumulative_usd: 13090.508431
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Market prices zero chance the Credit Card Competition Act becomes law in 2026."
  - "77% of all-time Polymarket volume hit in 24h, a near-total lifetime concentration."
  - "Late-session activity with days left in calendar year reads as final confirmation, not hope."
  - "Contract resolves end-of-year; zero pricing signals Congress will not act before recess."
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
      poly_vol_24h_usd: 10131.198
sources:
  - label: "ClearMarket market record: Which bills will become law in 2026?"
    url: "https://clearmarket.fyi/events/which-bills-will-become-law-in-2026"
    retrieved_at: "2026-12-22T07:47:52+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

The extreme lifetime-volume concentration at a zero price tells a desk this market is closing out a confirmed dead-letter legislative item, useful as a clean negative data point for any payments-sector regulatory calendar.
