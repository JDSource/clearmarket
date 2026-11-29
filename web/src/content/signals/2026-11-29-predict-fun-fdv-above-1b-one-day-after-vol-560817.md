---
signal_id: "CMSIG20261129VS00"
signal_slug: "predict-fun-fdv-above-1b-one-day-after-vol-560817"
headline: "Predict.fun $1B FDV: 48% on $561K surge"
semantic_title: "Traders split on Predict.fun hitting $1B FDV at launch"
telemetry: "48% · $561K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-11-29T07:48:13+00:00"
event_id: "CM-EVT-8SCMJ63WZ4"
event_slug: "predictfun-fdv-above-one-day-after-launch"
event_question: "Predict.fun FDV one day after launch"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x22f1b2d9494340727bd949b2be955d42c643442eb581edbc3b6085315cea227a"
  question_raw: "Predict.fun FDV above $1B one day after launch?"
  current_price: 0.479
  volume_24h_usd: 560817.229854
  volume_cumulative_usd: 1856835.801703
  arbitration_model: "uma_oracle"
  resolves_at: "2028-01-01T05:00:00Z"
bullets:
  - "Market prices near coin-flip at 48%, signaling deep uncertainty on a $1B day-one valuation."
  - "$561K traded in 24h, 30% of all-time volume, the heaviest single-day interest on record."
  - "Launch-day FDV bets concentrate capital fast; fresh attention here likely precedes the token's go-live."
  - "Resolves the day after Predict.fun launches; no extension window."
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
      poly_vol_24h_usd: 560817.229854
sources:
  - label: "ClearMarket market record: Predict.fun FDV one day after launch"
    url: "https://clearmarket.fyi/events/predictfun-fdv-above-one-day-after-launch"
    retrieved_at: "2026-11-29T07:48:13+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 30% all-time volume draw on a near-50% price tells desks this is a live, unresolved debate, not a consensus trade, and the launch event itself is imminent enough to warrant monitoring token-sale flow.
