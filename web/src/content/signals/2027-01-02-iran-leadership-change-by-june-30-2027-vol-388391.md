---
signal_id: "CMSIG20270102VS05"
signal_slug: "iran-leadership-change-by-june-30-2027-vol-388391"
headline: "Iran change by Jun 30: 80% on $388K volume"
semantic_title: "Iran leadership change by June holds near 80% on rising volume"
telemetry: "80% · $388K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-02T07:48:39+00:00"
event_id: "CM-EVT-TYRP27H901"
event_slug: "iran-leadership-change-by"
event_question: "Iran leadership change by...?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xe802435286a79c0086810443a824d596619a6f34f901c112f0b70e4e140d6165"
  question_raw: "Iran leadership change by June 30, 2027?"
  current_price: 0.8
  volume_24h_usd: 388391.614935
  volume_cumulative_usd: 1380868.54093
  arbitration_model: "uma_oracle"
  resolves_at: "2027-07-01T03:59:00Z"
bullets:
  - "Polymarket prices Iran leadership change by June 30, 2027 at 80%, only a 4-point premium over the February contract."
  - "24h volume of $388K is 28% of all-time on a much deeper $1.38M market, the largest notional spike in the Iran term structure."
  - "The June contract draws the most liquidity, likely serving as the benchmark leg for cross-contract spread positioning."
  - "Resolves June 30, 2027."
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
      poly_vol_24h_usd: 388391.614935
sources:
  - label: "ClearMarket market record: Iran leadership change by...?"
    url: "https://clearmarket.fyi/events/iran-leadership-change-by"
    retrieved_at: "2027-01-02T07:48:39+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

As the deepest and most active leg of the Iran term structure, the June contract's volume surge is the key reference for desks building hedges or spreads, its 80% print is the market's consensus anchor on Iranian leadership timing.
