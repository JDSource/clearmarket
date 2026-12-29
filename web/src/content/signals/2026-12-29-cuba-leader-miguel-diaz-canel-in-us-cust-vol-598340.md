---
signal_id: "CMSIG20261229VS00"
signal_slug: "cuba-leader-miguel-diaz-canel-in-us-cust-vol-598340"
headline: "Díaz-Canel US custody: 3% on $598K surge"
semantic_title: "Traders pile into Díaz-Canel US custody by Dec 31, odds stay at 3%"
telemetry: "3% · $598K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-29T07:48:13+00:00"
event_id: "CM-EVT-3HNBRWVPY4"
event_slug: "cuba-leader-miguel-diaz-canel-in-us-custody-by-june-30"
event_question: "Will Cuba's leader Miguel Diaz-Canel be in US custody by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x589999f82d52ad2488966376163597d04b8dc230bbdddc9bcfc83fbc39ad34d1"
  question_raw: "Cuba leader Miguel Diaz-Canel in US custody by December 31?"
  current_price: 0.033
  volume_24h_usd: 598340.254479
  volume_cumulative_usd: 982254.885468
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Priced at 3%: Polymarket traders see near-zero chance of Díaz-Canel in US custody before year-end."
  - "$598K traded in 24h, 61% of all-time volume floods in two days before the Dec 31 deadline."
  - "Surge likely driven by speculative positioning as the Cuba crisis narrative peaks heading into the new year."
  - "Contract resolves Dec 31; near-zero odds suggest volume is noise or hedging, not informed directional flow."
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
      poly_vol_24h_usd: 598340.254479
sources:
  - label: "ClearMarket market record: Will Cuba's leader Miguel Diaz-Canel be in US custody b"
    url: "https://clearmarket.fyi/events/cuba-leader-miguel-diaz-canel-in-us-custody-by-june-30"
    retrieved_at: "2026-12-29T07:48:13+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

An overwhelming share of lifetime volume arriving at a 3% price two days before expiry signals speculative bottom-fishing or coordinated noise rather than any credible intelligence on the geopolitical event.
