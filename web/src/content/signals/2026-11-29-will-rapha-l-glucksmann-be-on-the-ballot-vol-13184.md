---
signal_id: "CMSIG20261129VS01"
signal_slug: "will-rapha-l-glucksmann-be-on-the-ballot-vol-13184"
headline: "Glucksmann 2027 ballot: 63% on $13K surge"
semantic_title: "Glucksmann 2027 ballot odds hold above 50% on fresh volume"
telemetry: "63% · $13K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-11-29T07:48:13+00:00"
event_id: "CM-EVT-6Q8LZ5QQW0"
event_slug: "2027-french-presidential-election-who-will-be-on-the-ballot"
event_question: "Will Marine Le Pen be on the ballot for the 2027 French presidential election?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x7e5a574615c94e01e4ac3279b2d4b25c8d3635bc1c622bcf73ce2a3c7407096f"
  question_raw: "Will Raphaël Glucksmann be on the ballot for the 2027 French presidential election?"
  current_price: 0.63
  volume_24h_usd: 13184.555400000001
  volume_cumulative_usd: 52436.01925800001
  arbitration_model: "uma_oracle"
  resolves_at: "2027-04-17T00:00:00Z"
bullets:
  - "Polymarket prices Glucksmann's candidacy at 63%, implying the market leans toward him entering the race."
  - "$13K in 24h represents 25% of all-time contract volume, a meaningful activity spike on a thin market."
  - "Rising PS/left-coalition positioning ahead of 2027 cycle draws fresh attention to candidacy declarations."
  - "Resolves on whether Glucksmann is an official candidate on the 2027 French presidential ballot."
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
      poly_vol_24h_usd: 13184.555400000001
sources:
  - label: "ClearMarket market record: Will Marine Le Pen be on the ballot for the 2027 French"
    url: "https://clearmarket.fyi/events/2027-french-presidential-election-who-will-be-on-the-ballot"
    retrieved_at: "2026-11-29T07:48:13+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 25% all-time volume day on a low-liquidity political contract suggests a news catalyst or insider-informed positioning around Glucksmann's candidacy timeline, worth flagging for European political-risk monitoring.
