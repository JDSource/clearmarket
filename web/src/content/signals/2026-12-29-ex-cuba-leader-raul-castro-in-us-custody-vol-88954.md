---
signal_id: "CMSIG20261229VS02"
signal_slug: "ex-cuba-leader-raul-castro-in-us-custody-vol-88954"
headline: "Raul Castro US custody: 2% on $89K volume"
semantic_title: "Heavy trading tests the Raul Castro US custody contract, odds sit at 2%"
telemetry: "2% · $89K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-29T07:48:13+00:00"
event_id: "CM-EVT-3S08F14384"
event_slug: "ex-cuba-leader-raul-castro-in-us-custody-by"
event_question: "Will ex-Cuba leader Raul Castro be in US custody in 2026? (multi-deadline series)"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xc476305664a8b06e1df5151daef77e35f90d632bd2ecc1ea29f1c945e4e1c98a"
  question_raw: "Ex-Cuba leader Raul Castro in US custody by December 31?"
  current_price: 0.022
  volume_24h_usd: 88954.453151
  volume_cumulative_usd: 187487.631783
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Priced at 2%: Market assigns near-zero odds of Raul Castro in US custody before Dec 31."
  - "$89K traded in 24h, equal to 47% of all-time volume, a sharp late-window concentration."
  - "Third Cuba-regime contract spiking simultaneously; pattern across all three suggests a coordinated narrative event."
  - "Resolves Dec 31; two-day shelf life and 2% pricing make this a terminal noise trade."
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
      poly_vol_24h_usd: 88954.453151
sources:
  - label: "ClearMarket market record: Will ex-Cuba leader Raul Castro be in US custody in 202"
    url: "https://clearmarket.fyi/events/ex-cuba-leader-raul-castro-in-us-custody-by"
    retrieved_at: "2026-12-29T07:48:13+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Three correlated Cuba contracts all printing large all-time-volume shares on the same day at sub-5% prices is a signal of a viral rumor cycle, desks should flag the narrative origin rather than act on the contracts themselves.
