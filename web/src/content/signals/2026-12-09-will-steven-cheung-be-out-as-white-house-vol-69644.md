---
signal_id: "CMSIG20261209VS01"
signal_slug: "will-steven-cheung-be-out-as-white-house-vol-69644"
headline: "Cheung WH comms out by 2027: 30% on $70K"
semantic_title: "Traders back Cheung exit odds at 30% with rare volume burst"
telemetry: "30% · $70K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-09T07:48:30+00:00"
event_id: "CM-EVT-Z5Z4K6WBZ9"
event_slug: "kxtrumpadminleave-26dec31"
event_question: "Will someone leave their role in the Trump administration in 2026?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXTRUMPADMINLEAVE-26JUN-SCHE"
  question_raw: "Will Steven Cheung be out as White House Communications Director before 2027?"
  current_price: 0.3
  volume_24h_usd: 69644.5
  volume_cumulative_usd: 78282.67
  arbitration_model: "kalshi_staff"
  resolves_at: "2027-01-07T15:00:00Z"
bullets:
  - "Kalshi prices Steven Cheung's departure before 2027 at 30%, a meaningful but minority probability."
  - "$69.6K traded in 24h represents 89% of all-time volume, signaling a near-fresh market suddenly active."
  - "Surge likely reflects breaking news or credible reporting on White House staff dynamics."
  - "Resolves on whether Cheung leaves the Communications Director role before January 1, 2027."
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
      kalshi_vol_24h_usd: 69644.5
sources:
  - label: "ClearMarket market record: Will someone leave their role in the Trump administrati"
    url: "https://clearmarket.fyi/events/kxtrumpadminleave-26dec31"
    retrieved_at: "2026-12-09T07:48:30+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

With 89% of all-time volume arriving in a single day, this is effectively a new market coming alive, a desk monitoring White House personnel risk should treat this as an attention signal ahead of potential news.
