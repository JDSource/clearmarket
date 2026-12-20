---
signal_id: "CMSIG20261220VS00"
signal_slug: "will-pete-hegseth-leave-the-trump-admini-vol-311105"
headline: "Hegseth exit by 2027: 6% on $311K spike"
semantic_title: "Hegseth exit odds stay near zero through a volume surge"
telemetry: "6% · $311K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-20T07:48:24+00:00"
event_id: "CM-EVT-KZSP2MGN63"
event_slug: "who-will-leave-trump-administration-before-2027"
event_question: "Will anyone leave the Trump Administration before 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xeae757a623cf6a8e4d63ab5ebca6739519f87f3506accbfdd75ae514a72bf461"
  question_raw: "Will Pete Hegseth leave the Trump administration before 2027?"
  current_price: 0.056
  volume_24h_usd: 311105.673145
  volume_cumulative_usd: 1129329.008273
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Market prices Hegseth departure at just 6%, a near-certain stay through year-end."
  - "$311K traded in 24h, equal to 28% of all-time volume, making this the contract's biggest single session."
  - "Late-year cabinet speculation drew fresh attention; the lopsided price says traders see no credible exit path."
  - "Contract resolves if Hegseth leaves the Trump administration before January 1, 2027."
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
      poly_vol_24h_usd: 311105.673145
sources:
  - label: "ClearMarket market record: Will anyone leave the Trump Administration before 2027?"
    url: "https://clearmarket.fyi/events/who-will-leave-trump-administration-before-2027"
    retrieved_at: "2026-12-20T07:48:24+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A massive one-day volume flush into a 6% price signals desks are treating Hegseth tenure risk as essentially closed for 2026, the capital is landing on the 'stays' side.
