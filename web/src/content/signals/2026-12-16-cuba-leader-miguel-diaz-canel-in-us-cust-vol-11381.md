---
signal_id: "CMSIG20261216VS02"
signal_slug: "cuba-leader-miguel-diaz-canel-in-us-cust-vol-11381"
headline: "Diaz-Canel US custody by Dec 31: 4% on $11K spike"
semantic_title: "Long-shot Cuba custody bet draws a volume surge, stays at 4%"
telemetry: "4% · $11K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-16T07:48:26+00:00"
event_id: "CM-EVT-3HNBRWVPY4"
event_slug: "cuba-leader-miguel-diaz-canel-in-us-custody-by-june-30"
event_question: "Will Cuba's leader Miguel Diaz-Canel be in US custody by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x589999f82d52ad2488966376163597d04b8dc230bbdddc9bcfc83fbc39ad34d1"
  question_raw: "Cuba leader Miguel Diaz-Canel in US custody by December 31?"
  current_price: 0.036
  volume_24h_usd: 11381.105956
  volume_cumulative_usd: 34194.827682
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices Diaz-Canel in US custody by December 31 at just 4%, a deep long-shot."
  - "33% of all-time contract volume traded in 24h, the sharpest single-day concentration of the three spikes."
  - "Geopolitical headlines around Cuba-US relations or unverified social media claims likely triggered the attention."
  - "Hard December 31 deadline; near-zero pricing reflects market consensus that the scenario remains highly improbable."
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
      poly_vol_24h_usd: 11381.105956
sources:
  - label: "ClearMarket market record: Will Cuba's leader Miguel Diaz-Canel be in US custody b"
    url: "https://clearmarket.fyi/events/cuba-leader-miguel-diaz-canel-in-us-custody-by-june-30"
    retrieved_at: "2026-12-16T07:48:26+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 4% price holding firm through a volume burst representing a third of all-time activity signals the market is actively rejecting a viral geopolitical rumor, useful for desks monitoring Cuba/US risk narratives.
