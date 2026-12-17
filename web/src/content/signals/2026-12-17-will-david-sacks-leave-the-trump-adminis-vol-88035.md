---
signal_id: "CMSIG20261217VS00"
signal_slug: "will-david-sacks-leave-the-trump-adminis-vol-88035"
headline: "Sacks exit before 2027: 3% on $88K surge"
semantic_title: "Traders back Sacks staying through 2026 at long-shot odds"
telemetry: "3% · $88K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-17T07:48:30+00:00"
event_id: "CM-EVT-KZSP2MGN63"
event_slug: "who-will-leave-trump-administration-before-2027"
event_question: "Will anyone leave the Trump Administration before 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x41e7c27975bd53fe08a5ab30960934bfea92b60b88f56ee9d9b42b8b0c97d98d"
  question_raw: "Will David Sacks leave the Trump administration before 2027?"
  current_price: 0.027
  volume_24h_usd: 88035.728006
  volume_cumulative_usd: 183460.360608
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Market prices only a 3% chance Sacks departs the Trump administration before year-end."
  - "Polymarket logged $88K in 24h volume, 48% of all-time handle, a sharp attention spike."
  - "Year-end proximity focuses minds; heavy trading into a near-expiry date amplifies signal."
  - "Contract resolves if Sacks formally leaves any AI/crypto policy role before Jan 1, 2027."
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
      poly_vol_24h_usd: 88035.728006
sources:
  - label: "ClearMarket market record: Will anyone leave the Trump Administration before 2027?"
    url: "https://clearmarket.fyi/events/who-will-leave-trump-administration-before-2027"
    retrieved_at: "2026-12-17T07:48:30+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A desk should read this as the market treating a Sacks exit as essentially off the table for 2026, with the volume surge likely driven by end-of-year position squaring rather than any directional thesis.
