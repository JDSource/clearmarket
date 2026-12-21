---
signal_id: "CMSIG20261221VS00"
signal_slug: "will-export-control-chip-security-become-vol-25652"
headline: "Export-control chip security: 44% on $25K surge"
semantic_title: "Chip export-control security law stays below 50% late in year"
telemetry: "44% · $26K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-21T07:47:42+00:00"
event_id: "CM-EVT-L4XLBWP2Z8"
event_slug: "which-bills-will-become-law-in-2026"
event_question: "Which bills will become law in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xbd264d3ca85be3e899ba8cf8f5599369c673378b0574c83fc5dc96cc1c231f40"
  question_raw: "Will Export-control chip security become law this year?"
  current_price: 0.44
  volume_24h_usd: 25652.380005
  volume_cumulative_usd: 79158.882859
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Market prices a 44% chance this chip security export-control bill clears into law before year-end."
  - "Polymarket logged $25,652 in 24h volume, 32% of the contract's entire all-time handle in a single day."
  - "Late-session legislative calendar compression draws fresh attention; Congress faces days, not weeks, to act."
  - "Contract resolves on whether the bill is signed into law by Dec 31, 2026."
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
      poly_vol_24h_usd: 25652.380005
sources:
  - label: "ClearMarket market record: Which bills will become law in 2026?"
    url: "https://clearmarket.fyi/events/which-bills-will-become-law-in-2026"
    retrieved_at: "2026-12-21T07:47:42+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A one-day volume burst consuming nearly a third of all-time liquidity signals desks are repricing end-of-session legislative risk on chip security controls with hours left on the calendar.
