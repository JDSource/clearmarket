---
signal_id: "CMSIG20261209VS00"
signal_slug: "will-the-federal-reserve-hike-rates-by-2-vol-5193214"
headline: "Fed Dec hike: 98% on $5.2M surge"
semantic_title: "A December Fed hike bets near certainty on heavy volume"
telemetry: "98% · $5.2M 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-09T07:48:30+00:00"
event_id: "CM-EVT-FKPVVZFMR8"
event_slug: "kxfeddecision-26dec"
event_question: "Will the Federal Reserve make a decision in December 2026?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFEDDECISION-26DEC-H25"
  question_raw: "Will the Federal Reserve Hike rates by 25bps at their December 2026 meeting?"
  current_price: 0.98
  volume_24h_usd: 5193214.72
  volume_cumulative_usd: 14998190.23
  arbitration_model: "kalshi_staff"
  resolves_at: "2026-12-09T19:05:00Z"
bullets:
  - "Kalshi prices a 25bps December 2026 Fed hike at 98%, near-certain conviction."
  - "$5.2M traded in 24h, equal to 35% of all-time volume on this contract."
  - "Fresh capital deployment ahead of the December FOMC meeting locks in the hiking call."
  - "Resolves on the Fed's December 2026 rate decision."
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
      kalshi_vol_24h_usd: 5193214.72
sources:
  - label: "ClearMarket market record: Will the Federal Reserve make a decision in December 20"
    url: "https://clearmarket.fyi/events/kxfeddecision-26dec"
    retrieved_at: "2026-12-09T07:48:30+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

The scale and concentration of today's volume, 35% of all-time flow in a single session, signals that desks are actively hedging or expressing near-unanimous conviction that the Fed delivers a 25bps hike this month.
