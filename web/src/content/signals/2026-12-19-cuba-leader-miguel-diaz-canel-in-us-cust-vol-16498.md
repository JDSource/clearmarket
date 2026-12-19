---
signal_id: "CMSIG20261219VS00"
signal_slug: "cuba-leader-miguel-diaz-canel-in-us-cust-vol-16498"
headline: "Diaz-Canel US custody: 8% on $16K surge"
semantic_title: "Cuba Diaz-Canel US custody by Dec 31 stays a long shot"
telemetry: "8% · $16K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-19T07:48:07+00:00"
event_id: "CM-EVT-3HNBRWVPY4"
event_slug: "cuba-leader-miguel-diaz-canel-in-us-custody-by-june-30"
event_question: "Will Cuba's leader Miguel Diaz-Canel be in US custody by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x589999f82d52ad2488966376163597d04b8dc230bbdddc9bcfc83fbc39ad34d1"
  question_raw: "Cuba leader Miguel Diaz-Canel in US custody by December 31?"
  current_price: 0.077
  volume_24h_usd: 16498.270437
  volume_cumulative_usd: 59975.75277
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Market prices only an 8% chance Diaz-Canel enters US custody before year-end, overwhelmingly skeptical."
  - "28% of all-time volume hit in 24 hours, signaling a sharp burst of fresh speculative attention on a near-zero-day horizon."
  - "Surge likely reflects geopolitical news flow around Cuba-US relations or year-end position-taking; attention often precedes a catalyst."
  - "Contract resolves December 31, any remaining premium evaporates in 12 days if no action materializes."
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
      poly_vol_24h_usd: 16498.270437
sources:
  - label: "ClearMarket market record: Will Cuba's leader Miguel Diaz-Canel be in US custody b"
    url: "https://clearmarket.fyi/events/cuba-leader-miguel-diaz-canel-in-us-custody-by-june-30"
    retrieved_at: "2026-12-19T07:48:07+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A concentrated 28% all-time volume spike into an 8% contract with 12 days to resolution suggests desks are either hedging against a low-probability regime shock or speculating on a Cuba-US diplomatic surprise into year-end.
