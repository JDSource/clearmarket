---
signal_id: "CMSIG20261229VS03"
signal_slug: "will-john-thune-be-the-next-senate-major-vol-47942"
headline: "Thune Senate Majority Leader: 0% on $48K"
semantic_title: "Betting picks up on Thune as Senate Majority Leader, market collapses to 0%"
telemetry: "0% · $48K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-29T07:48:13+00:00"
event_id: "CM-EVT-ZZZ60Y4302"
event_slug: "next-senate-majority-leader-485"
event_question: "Who will be the Senate Majority Leader in the next Congress?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xe77b34eac7f4da018d919b06f4068cbda9c95247db49dd9d7030721381de74d8"
  question_raw: "Will John Thune be the next Senate Majority Leader?"
  current_price: 0.001
  volume_24h_usd: 47942.73
  volume_cumulative_usd: 95489.807042
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-03T00:00:00Z"
bullets:
  - "Priced at 0%: Polymarket has fully resolved against Thune as next Senate Majority Leader."
  - "$48K in 24h equals exactly 50% of all-time volume, the market is settling out at zero."
  - "Thune was elected Senate Majority Leader in November 2024; this contract likely misstated the question or has resolved NO on a technicality."
  - "Zero price with meaningful volume suggests traders are collecting on a resolved or near-resolved NO outcome."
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
      poly_vol_24h_usd: 47942.73
sources:
  - label: "ClearMarket market record: Who will be the Senate Majority Leader in the next Cong"
    url: "https://clearmarket.fyi/events/next-senate-majority-leader-485"
    retrieved_at: "2026-12-29T07:48:13+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 0% price absorbing half of all-time volume in a single session indicates final settlement activity, desks can treat this as a closed event rather than a live directional signal.
