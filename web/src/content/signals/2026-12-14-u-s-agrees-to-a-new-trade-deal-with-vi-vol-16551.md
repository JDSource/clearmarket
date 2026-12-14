---
signal_id: "CMSIG20261214VS01"
signal_slug: "u-s-agrees-to-a-new-trade-deal-with-vi-vol-16551"
headline: "U.S.-Vietnam trade deal: 5% on $17K volume"
semantic_title: "Long-shot odds on a U.S.-Vietnam deal hold under 25%"
telemetry: "5% · $17K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-14T07:48:03+00:00"
event_id: "CM-EVT-RNYN7VH246"
event_slug: "which-countries-will-trump-make-new-trade-deals-with-before-2027-921"
event_question: "Will Trump make new trade deals with specific countries before 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xd60f9b0c5ce8c507e463731b67017dec027eea02bf4bfd3c3dccb364fc2262b7"
  question_raw: "U.S. agrees to a new trade deal with \"Vietnam\" before 2027?"
  current_price: 0.049
  volume_24h_usd: 16551.614188
  volume_cumulative_usd: 45547.611413
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices a U.S.-Vietnam trade deal before 2027 at just 5%, market treats it as a tail event."
  - "24h volume of $16.5K is 36% of all-time, a sharp single-session spike into an expiring contract."
  - "With under three weeks to resolution, fresh attention likely reflects last-minute headline risk around U.S.-Asia trade diplomacy."
  - "Contract resolves on any formally agreed U.S.-Vietnam trade deal announced before January 1, 2027."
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
      poly_vol_24h_usd: 16551.614188
sources:
  - label: "ClearMarket market record: Will Trump make new trade deals with specific countries"
    url: "https://clearmarket.fyi/events/which-countries-will-trump-make-new-trade-deals-with-before-2027-921"
    retrieved_at: "2026-12-14T07:48:03+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A rush of volume into a 5% contract this close to expiry signals desks are treating this as cheap optionality on a surprise diplomatic announcement, not a directional view on likelihood.
