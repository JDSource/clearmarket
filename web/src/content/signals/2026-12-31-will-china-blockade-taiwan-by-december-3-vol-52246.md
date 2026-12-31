---
signal_id: "CMSIG20261231VS06"
signal_slug: "will-china-blockade-taiwan-by-december-3-vol-52246"
headline: "China blockades Taiwan by 2027: 16% on $52K"
semantic_title: "China Taiwan blockade by 2027 draws fresh capital at long-shot odds"
telemetry: "16% · $52K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-31T07:48:32+00:00"
event_id: "CM-EVT-JFPFGG3Q06"
event_slug: "will-china-blockade-taiwan-by-in-2026"
event_question: "Will China blockade Taiwan by 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x88d94a120cac3331616d82b949de1d65d9a098a4bae3a86ada3fac1d0bd08f89"
  question_raw: "Will China blockade Taiwan by December 31, 2027?"
  current_price: 0.16
  volume_24h_usd: 52246.788746
  volume_cumulative_usd: 175361.385816
  arbitration_model: "uma_oracle"
  resolves_at: "2028-01-01T04:59:00Z"
bullets:
  - "Polymarket prices a China blockade of Taiwan by Dec 31, 2027 at 16%, a tail risk the market keeps alive."
  - "$52K in 24h is 30% of all-time volume, a meaningful single-session concentration on a long-dated geopolitical contract."
  - "Year-end defense and geopolitical portfolio hedging likely driving fresh interest into the contract."
  - "Resolves Dec 31, 2027 on a verified Chinese blockade action."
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
      poly_vol_24h_usd: 52246.788746
sources:
  - label: "ClearMarket market record: Will China blockade Taiwan by 2027?"
    url: "https://clearmarket.fyi/events/will-china-blockade-taiwan-by-in-2026"
    retrieved_at: "2026-12-31T07:48:32+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Thirty percent of lifetime volume arriving in one session on a 16% tail-risk geopolitical contract suggests active hedging demand, desks with Indo-Pacific or semiconductor supply-chain exposure should monitor this price as a consensus geopolitical risk gauge heading into 2027.
