---
signal_id: "CMSIG20270102VS04"
signal_slug: "iran-leadership-change-by-february-28-2-vol-140215"
headline: "Iran change by Feb 28: 77% on $140K surge"
semantic_title: "Fresh volume tests Iran change odds through February at 77%"
telemetry: "77% · $140K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-02T07:48:39+00:00"
event_id: "CM-EVT-TYRP27H901"
event_slug: "iran-leadership-change-by"
event_question: "Iran leadership change by...?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5cf7a3d43884fb515f8896720ea1b25c606baa2d60f2cafb8a624116b4cc63ea"
  question_raw: "Iran leadership change by February 28, 2027?"
  current_price: 0.77
  volume_24h_usd: 140215.394174
  volume_cumulative_usd: 175089.862538
  arbitration_model: "uma_oracle"
  resolves_at: "2027-03-01T04:59:00Z"
bullets:
  - "Polymarket prices Iran leadership change by February 28, 2027 at 77%, high conviction on a sub-60-day window."
  - "24h volume of $140K is 80% of all-time, indicating this contract is newly liquid and drawing immediate interest."
  - "Pricing within 2 points of the March contract suggests the market sees negligible incremental risk between February and March horizons."
  - "Resolves February 28, 2027."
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
      poly_vol_24h_usd: 140215.394174
sources:
  - label: "ClearMarket market record: Iran leadership change by...?"
    url: "https://clearmarket.fyi/events/iran-leadership-change-by"
    retrieved_at: "2027-01-02T07:48:39+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

An 80% all-time volume day on the February contract at near-parity with March tells desks the event probability is being front-loaded aggressively, the term structure is nearly flat between Feb and Mar, a rare signal.
