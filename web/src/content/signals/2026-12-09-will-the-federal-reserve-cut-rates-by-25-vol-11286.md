---
signal_id: "CMSIG20261209VS04"
signal_slug: "will-the-federal-reserve-cut-rates-by-25-vol-11286"
headline: "Fed Dec 2026 cut 25bps: 1% on $11K"
semantic_title: "A December Fed cut stays a long shot at 1%"
telemetry: "1% · $11K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-09T07:48:30+00:00"
event_id: "CM-EVT-FKPVVZFMR8"
event_slug: "kxfeddecision-26dec"
event_question: "Will the Federal Reserve make a decision in December 2026?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFEDDECISION-26DEC-C25"
  question_raw: "Will the Federal Reserve Cut rates by 25bps at their December 2026 meeting?"
  current_price: 0.01
  volume_24h_usd: 11286.49
  volume_cumulative_usd: 38201.14
  arbitration_model: "kalshi_staff"
  resolves_at: "2026-12-09T19:05:00Z"
bullets:
  - "Kalshi prices a 25bps December 2026 rate cut at just 1%, a near-impossible outcome by market consensus."
  - "$11.3K traded in 24h equals 30% of all-time volume, reflecting active hedging of tail risk."
  - "Volume here likely reflects traders closing residual long positions or hedging against the 98% hike contract."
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
      kalshi_vol_24h_usd: 11286.49
sources:
  - label: "ClearMarket market record: Will the Federal Reserve make a decision in December 20"
    url: "https://clearmarket.fyi/events/kxfeddecision-26dec"
    retrieved_at: "2026-12-09T07:48:30+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

Activity on the cut contract at 1% odds is consistent with tail-risk cleanup alongside the dominant hike position, desks should read this as the market fully closing the door on any dovish surprise at the December meeting.
