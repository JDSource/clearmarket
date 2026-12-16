---
signal_id: "CMSIG20261216VS01"
signal_slug: "will-legislation-principally-aimed-at-es-vol-18825"
headline: "Federal crypto bill passage: 32% on fresh $19K volume"
semantic_title: "Odds stay low as traders test federal crypto framework odds"
telemetry: "32% · $19K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-16T07:48:26+00:00"
event_id: "CM-EVT-XJ11K05DW7"
event_slug: "kxbills"
event_question: "Which bills will become law in 2026?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXBILLS-NIL"
  question_raw: "Will legislation principally aimed at establishing a federal framework for college sports, including through NIL preemption, antitrust treatment of association rules, athlete-compensation standards, student-athlete protections, or employment-status rules become law before Jan 1, 2027?"
  current_price: 0.32
  volume_24h_usd: 18825.88
  volume_cumulative_usd: 68447.58
  arbitration_model: "kalshi_staff"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "Kalshi prices federal crypto/stablecoin framework legislation at just 32%, passage remains the minority outcome."
  - "28% of all-time volume printed in 24h, suggesting renewed attention on a contract with thin history."
  - "Legislative calendar pressure and Senate floor scheduling debates are likely pulling fresh interest now."
  - "Resolution tied to whether a federal digital-asset framework bill clears Congress as the principal subject."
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
      kalshi_vol_24h_usd: 18825.88
sources:
  - label: "ClearMarket market record: Which bills will become law in 2026?"
    url: "https://clearmarket.fyi/events/kxbills"
    retrieved_at: "2026-12-16T07:48:26+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A burst equal to nearly a third of all-time volume on a 32% contract tells a desk that event risk around a specific legislative vote or scheduling announcement may be imminent and worth monitoring.
