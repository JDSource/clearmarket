---
signal_id: "CMSIG20261231VS02"
signal_slug: "iran-leadership-change-by-january-31-20-vol-32990"
headline: "Iran leadership change by Jan 31: 9% on $33K"
semantic_title: "Iran leadership change by Jan 31 holds at long-shot odds"
telemetry: "9% · $33K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-31T07:48:32+00:00"
event_id: "CM-EVT-TYRP27H901"
event_slug: "iran-leadership-change-by"
event_question: "Will there be a change in Iran's leadership by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x47f30de9cdccf767c0e521b10045eb7411055f7806a6255443ad7e78acf14f0a"
  question_raw: "Iran leadership change by January 31, 2027?"
  current_price: 0.088
  volume_24h_usd: 32990.282388
  volume_cumulative_usd: 40859.809255
  arbitration_model: "uma_oracle"
  resolves_at: "2027-02-01T04:59:00Z"
bullets:
  - "Polymarket prices an Iran leadership change by Jan 31, 2027 at 9%, market treats it as unlikely but non-trivial."
  - "$33K in 24h is 81% of all-time volume, almost the entire contract's history compressed into one session."
  - "Geopolitical year-end flow and sanctions/nuclear diplomacy headlines likely catalyzing fresh positioning."
  - "Resolves Jan 31, 2027 on verified leadership change."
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
      poly_vol_24h_usd: 32990.282388
sources:
  - label: "ClearMarket market record: Will there be a change in Iran's leadership by 2026?"
    url: "https://clearmarket.fyi/events/iran-leadership-change-by"
    retrieved_at: "2026-12-31T07:48:32+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Eighty-one percent of all-time volume in a single day on a geopolitical tail-risk contract is a sharp signal, desks running Middle East exposure should treat this as the market repricing near-term regime-instability risk ahead of a hard January deadline.
