---
signal_id: "CMSIG20261215VS00"
signal_slug: "u-s-agrees-to-a-new-trade-deal-with-vi-vol-39052"
headline: "U.S.-Vietnam trade deal by 2027: 4% on $39K surge"
semantic_title: "Traders pile into the Vietnam trade deal at long-shot odds"
telemetry: "4% · $39K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-15T07:47:54+00:00"
event_id: "CM-EVT-RNYN7VH246"
event_slug: "which-countries-will-trump-make-new-trade-deals-with-before-2027-921"
event_question: "Will Trump make new trade deals with specific countries before 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xd60f9b0c5ce8c507e463731b67017dec027eea02bf4bfd3c3dccb364fc2262b7"
  question_raw: "U.S. agrees to a new trade deal with \"Vietnam\" before 2027?"
  current_price: 0.035
  volume_24h_usd: 39052.555709
  volume_cumulative_usd: 84600.167122
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Market prices only a 4% chance the U.S. seals a formal trade deal with Vietnam before 2027."
  - "24h volume of $39K represents 46% of all-time contract volume, a sharp single-day concentration."
  - "With two weeks left in 2026, fresh attention likely reflects end-of-year positioning or a news catalyst."
  - "Contract resolves by Dec 31, 2026, the closing window is compressing fast."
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
      poly_vol_24h_usd: 39052.555709
sources:
  - label: "ClearMarket market record: Will Trump make new trade deals with specific countries"
    url: "https://clearmarket.fyi/events/which-countries-will-trump-make-new-trade-deals-with-before-2027-921"
    retrieved_at: "2026-12-15T07:47:54+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

The heavy volume at 4% odds signals a desk is either buying cheap lottery exposure on a late-breaking deal or aggressively laying the 'no' side before resolution.
