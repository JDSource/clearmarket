---
signal_id: "CMSIG20261229VS04"
signal_slug: "will-the-us-strike-10-countries-in-2026-vol-23725"
headline: "US strikes 10 countries in 2026: 2% on $24K"
semantic_title: "Odds hold low as traders back the US strikes 10 countries in 2026 contract"
telemetry: "2% · $24K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-29T07:48:13+00:00"
event_id: "CM-EVT-5855JBL478"
event_slug: "how-many-different-countries-will-the-us-strike-in-2026"
event_question: "Will the US conduct military action against more than one country in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x30a1d62f46f58d036cccd96b0e468ff3165e238cd3bef03441370ad3c1fd1b86"
  question_raw: "Will the US strike 10 countries in 2026?"
  current_price: 0.015
  volume_24h_usd: 23725.337418
  volume_cumulative_usd: 76698.213374
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Priced at 2%: Polymarket sees the US striking ten distinct countries in 2026 as a remote tail risk."
  - "$24K in 24h is 31% of all-time volume, modest in absolute terms but notable relative to contract history."
  - "Late-2026 positioning may reflect end-of-year portfolio cleanup or speculative interest in the multi-strike threshold."
  - "Resolution is year-end 2026; with two days left, 2% pricing implies the count has not reached ten."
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
      poly_vol_24h_usd: 23725.337418
sources:
  - label: "ClearMarket market record: Will the US conduct military action against more than o"
    url: "https://clearmarket.fyi/events/how-many-different-countries-will-the-us-strike-in-2026"
    retrieved_at: "2026-12-29T07:48:13+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Thin volume at a near-zero price in the final 48 hours suggests traders are closing speculative positions rather than pricing new information about US military activity.
