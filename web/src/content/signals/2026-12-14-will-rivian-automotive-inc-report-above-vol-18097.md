---
signal_id: "CMSIG20261214VS00"
signal_slug: "will-rivian-automotive-inc-report-above-vol-18097"
headline: "Rivian 46K deliveries: 98% on $18K surge"
semantic_title: "Traders back Rivian's 46K delivery bar with conviction"
telemetry: "98% · $18K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-14T07:48:03+00:00"
event_id: "CM-EVT-MNW3V0NLZ3"
event_slug: "kxrivna-28jandeliv"
event_question: "Will Rivian Automotive Inc. report Above 46000 total vehicles delivered in 2026?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXRIVNA-28JANDELIV-46000"
  question_raw: "Will Rivian Automotive Inc. report Above 46000 total vehicles delivered in 2026?"
  current_price: 0.98
  volume_24h_usd: 18097.69
  volume_cumulative_usd: 34411.76
  arbitration_model: "kalshi_staff"
  resolves_at: "2028-03-31T05:00:00Z"
bullets:
  - "Kalshi prices Rivian clearing 46K 2026 deliveries at 98%, near-certain outcome per market."
  - "24h volume of $18K is 53% of all-time handle, a majority of lifetime activity in one session."
  - "Late-December timing reflects year-end delivery data imminent, drawing final positioning."
  - "Resolves on Rivian's official 2026 full-year delivery report."
atomic_claims:
  - type: "volume_anomaly"
    provenance: "24h + cumulative volume direct from kalshi API; intensity = 24h/cumulative (derived)"
    field_provenance:
      volume_24h_usd:
        tier: "direct"
        method: "kalshi_api"
      intensity:
        tier: "derived"
        method: "arithmetic"
        inputs: ["volume_24h_usd", "volume_cumulative_usd"]
    liquidity_context:
      kalshi_vol_24h_usd: 18097.69
sources:
  - label: "ClearMarket market record: Will Rivian Automotive Inc. report Above 46000 total ve"
    url: "https://clearmarket.fyi/events/kxrivna-28jandeliv"
    retrieved_at: "2026-12-14T07:48:03+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

The volume surge into a 98% contract days before year-end delivery reporting suggests desks are either locking in near-riskless positions or hedging adjacent Rivian exposure with high-confidence resolution.
