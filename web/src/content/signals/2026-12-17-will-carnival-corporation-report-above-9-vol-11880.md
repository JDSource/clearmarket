---
signal_id: "CMSIG20261217VS04"
signal_slug: "will-carnival-corporation-report-above-9-vol-11880"
headline: "Carnival 97.1M berth days: 99% on $12K surge"
semantic_title: "Carnival berth-day target stays a near-certainty above 97.1M"
telemetry: "99% · $12K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-17T07:48:30+00:00"
event_id: "CM-EVT-MS1NKLYT14"
event_slug: "kxccla-28janalbd"
event_question: "Carnival Corporation available lower berths, 2026"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXCCLA-28JANALBD-97100000.0"
  question_raw: "Will Carnival Corporation report Above 97.1 million available lower berth days in 2026?"
  current_price: 0.99
  volume_24h_usd: 11880.0
  volume_cumulative_usd: 27587.96
  arbitration_model: "kalshi_staff"
  resolves_at: "2028-03-31T05:00:00Z"
bullets:
  - "Market prices a 99% chance Carnival Corporation reports above 97.1 million available lower berth days."
  - "$11.9K in 24h volume equals 43% of all-time handle, a concentrated end-of-period activity burst."
  - "Cruise industry capacity data tracking well above threshold as full-year figures near release."
  - "Contract resolves on Carnival's official annual capacity disclosure."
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
      kalshi_vol_24h_usd: 11880.0
sources:
  - label: "ClearMarket market record: Carnival Corporation available lower berths, 2026"
    url: "https://clearmarket.fyi/events/kxccla-28janalbd"
    retrieved_at: "2026-12-17T07:48:30+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A desk should view this as a yield-harvesting trade at the tail of resolution, with volume reflecting minor position accumulation rather than any reassessment of the underlying outcome.
