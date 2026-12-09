---
signal_id: "CMSIG20261209VS03"
signal_slug: "will-the-federal-reserve-hike-rates-by-0-vol-14694"
headline: "Fed Dec 2027 no-hike: 90% on $14.7K"
semantic_title: "December 2027 Fed pause stays the market call under light flow"
telemetry: "90% · $15K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-09T07:48:30+00:00"
event_id: "CM-EVT-D9GMMQLFR9"
event_slug: "kxfeddecision-27dec"
event_question: "Will the Federal Reserve make a decision in December 2027?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFEDDECISION-27DEC-H0"
  question_raw: "Will the Federal Reserve Hike rates by 0bps at their December 2027 meeting?"
  current_price: 0.9
  volume_24h_usd: 14694.78
  volume_cumulative_usd: 53577.36
  arbitration_model: "kalshi_staff"
  resolves_at: "2027-12-08T19:05:00Z"
bullets:
  - "Kalshi prices no rate change at the December 2027 FOMC meeting at 90%, market sees a prolonged pause."
  - "$14.7K in 24h represents 27% of all-time volume, modest but notable relative to thin all-time activity."
  - "Pricing aligns with adjacent 2027 contracts, suggesting coordinated rates-curve positioning."
  - "Resolves on the December 2027 FOMC rate decision."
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
      kalshi_vol_24h_usd: 14694.78
sources:
  - label: "ClearMarket market record: Will the Federal Reserve make a decision in December 20"
    url: "https://clearmarket.fyi/events/kxfeddecision-27dec"
    retrieved_at: "2026-12-09T07:48:30+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

The simultaneous activity across October and December 2027 no-hike contracts points to deliberate term-structure positioning rather than noise, desks appear to be expressing a view that the Fed holds through the entire back half of 2027.
