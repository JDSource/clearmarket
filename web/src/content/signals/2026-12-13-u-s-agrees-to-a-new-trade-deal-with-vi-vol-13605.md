---
signal_id: "CMSIG20261213VS00"
signal_slug: "u-s-agrees-to-a-new-trade-deal-with-vi-vol-13605"
headline: "U.S.-Vietnam trade deal: 6% on $13.6K surge"
semantic_title: "Long-shot odds hold on a U.S.-Vietnam trade deal by 2027"
telemetry: "6% · $14K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-13T07:48:07+00:00"
event_id: "CM-EVT-RNYN7VH246"
event_slug: "which-countries-will-trump-make-new-trade-deals-with-before-2027-921"
event_question: "Will Trump make new trade deals with specific countries before 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xd60f9b0c5ce8c507e463731b67017dec027eea02bf4bfd3c3dccb364fc2262b7"
  question_raw: "U.S. agrees to a new trade deal with \"Vietnam\" before 2027?"
  current_price: 0.056
  volume_24h_usd: 13605.728449
  volume_cumulative_usd: 28995.997225
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices only 6% chance a formal U.S.-Vietnam trade deal closes before Jan 1, 2027, market treats it as a near-miss at best."
  - "24h volume of $13.6K is 47% of the contract's all-time handle, signaling a sharp, concentrated burst of fresh attention."
  - "Late-year deadline pressure, fewer than three weeks to resolution, is drawing traders to price the tail risk explicitly."
  - "Contract resolves by end of 2026; no deal announcement means the 94% 'No' side collects."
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
      poly_vol_24h_usd: 13605.728449
sources:
  - label: "ClearMarket market record: Will Trump make new trade deals with specific countries"
    url: "https://clearmarket.fyi/events/which-countries-will-trump-make-new-trade-deals-with-before-2027-921"
    retrieved_at: "2026-12-13T07:48:07+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A near-term binary with less than three weeks to expiry absorbing nearly half its lifetime volume in one session, desks should flag this as deadline-driven attention, not a signal of deal progress, given the 6% print.
