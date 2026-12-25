---
signal_id: "CMSIG20261225VS01"
signal_slug: "variational-fdv-above-100m-one-day-afte-vol-138152"
headline: "Variational FDV >$100M day-one: 98% on $138K surge"
semantic_title: "Odds hold near certain on Variational $100M FDV at launch"
telemetry: "98% · $138K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-25T07:48:17+00:00"
event_id: "CM-EVT-DF3VMD05V6"
event_slug: "variational-fdv-above-one-day-after-launch"
event_question: "Variational FDV one day after launch"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xcb0435359047119a7c21536b540a98362a079cabb684746939faf9df9ab4774f"
  question_raw: "Variational FDV above $100M one day after launch?"
  current_price: 0.985
  volume_24h_usd: 138152.950445
  volume_cumulative_usd: 295599.589796
  arbitration_model: "uma_oracle"
  resolves_at: "2028-01-01T05:00:00Z"
bullets:
  - "Polymarket prices a 98% chance Variational's FDV clears $100M on its first trading day."
  - "24h volume of $138K represents 47% of all-time, signaling sharp new attention as launch nears."
  - "High conviction at 98% suggests the market treats $100M FDV as effectively a floor, not a threshold."
  - "Resolves the day after the token launches, contingent on Spike 0 contract first resolving YES."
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
      poly_vol_24h_usd: 138152.950445
sources:
  - label: "ClearMarket market record: Variational FDV one day after launch"
    url: "https://clearmarket.fyi/events/variational-fdv-above-one-day-after-launch"
    retrieved_at: "2026-12-25T07:48:17+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

With the launch-by-Dec-31 contract at 0%, this FDV contract is technically stranded, a desk should flag the logical inconsistency between the two Variational markets as a potential arb or data anomaly before acting on either price.
