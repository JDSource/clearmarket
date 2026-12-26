---
signal_id: "CMSIG20261226VS00"
signal_slug: "cuba-leader-miguel-diaz-canel-in-us-cust-vol-84415"
headline: "Díaz-Canel US custody: 7% on $84K surge"
semantic_title: "Traders back long-shot odds on Díaz-Canel US custody by Dec 31"
telemetry: "7% · $84K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-26T07:47:51+00:00"
event_id: "CM-EVT-3HNBRWVPY4"
event_slug: "cuba-leader-miguel-diaz-canel-in-us-custody-by-june-30"
event_question: "Will Cuba's leader Miguel Diaz-Canel be in US custody by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x589999f82d52ad2488966376163597d04b8dc230bbdddc9bcfc83fbc39ad34d1"
  question_raw: "Cuba leader Miguel Diaz-Canel in US custody by December 31?"
  current_price: 0.072
  volume_24h_usd: 84415.323975
  volume_cumulative_usd: 233982.020379
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Market prices only a 7% chance Cuba's leader is in US custody before year-end, deeply skeptical."
  - "36% of all-time volume hit in 24h ($84K of $234K lifetime), signaling sharp fresh attention on a near-dormant contract."
  - "Surge likely driven by end-of-year geopolitical positioning or unverified social-media speculation around Cuba policy."
  - "Contract resolves Dec 31, five days out, making any new information highly time-sensitive."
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
      poly_vol_24h_usd: 84415.323975
sources:
  - label: "ClearMarket market record: Will Cuba's leader Miguel Diaz-Canel be in US custody b"
    url: "https://clearmarket.fyi/events/cuba-leader-miguel-diaz-canel-in-us-custody-by-june-30"
    retrieved_at: "2026-12-26T07:47:51+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A desk should treat this as a tail-risk attention spike, the 7% price holds firm against heavy volume, suggesting the market is absorbing speculation without conviction, but the 36% all-time share in one session warrants monitoring for any Cuba-US diplomatic or enforcement news in the final days of December.
