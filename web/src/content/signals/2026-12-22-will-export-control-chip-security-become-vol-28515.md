---
signal_id: "CMSIG20261222VS01"
signal_slug: "will-export-control-chip-security-become-vol-28515"
headline: "Chip security export controls: 23% on $28K inflow"
semantic_title: "Traders back export-control chip security law at 23% year-end"
telemetry: "23% · $29K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-22T07:47:52+00:00"
event_id: "CM-EVT-L4XLBWP2Z8"
event_slug: "which-bills-will-become-law-in-2026"
event_question: "Which bills will become law in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xbd264d3ca85be3e899ba8cf8f5599369c673378b0574c83fc5dc96cc1c231f40"
  question_raw: "Will Export-control chip security become law this year?"
  current_price: 0.23
  volume_24h_usd: 28515.717031
  volume_cumulative_usd: 107674.59989
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Market prices a 23% chance export-control chip security legislation passes before year-end."
  - "24h volume of $28K is 26% of all-time, meaningful fresh interest into a thin contract."
  - "Late December activity suggests participants are repricing against a possible lame-duck legislative push."
  - "Contract resolves end of 2026; sub-25% pricing reflects low but non-trivial odds of passage."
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
      poly_vol_24h_usd: 28515.717031
sources:
  - label: "ClearMarket market record: Which bills will become law in 2026?"
    url: "https://clearmarket.fyi/events/which-bills-will-become-law-in-2026"
    retrieved_at: "2026-12-22T07:47:52+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Fresh capital entering a low-probability end-of-year legislative contract this close to recess signals a desk that someone is hedging against a surprise floor vote or executive-action substitute on semiconductor security controls.
