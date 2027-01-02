---
signal_id: "CMSIG20270102VS01"
signal_slug: "iran-leadership-change-by-december-31-2-vol-502476"
headline: "Iran leadership change by Dec 31: 84% on $502K"
semantic_title: "Iran leadership change by year-end draws heavy buying at 84%"
telemetry: "84% · $502K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-02T07:48:39+00:00"
event_id: "CM-EVT-TYRP27H901"
event_slug: "iran-leadership-change-by"
event_question: "Iran leadership change by...?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x6024184813f79dbd9b3d635aa738b7bdc919c3b633e1826e8c9816be900e9396"
  question_raw: "Iran leadership change by December 31, 2027?"
  current_price: 0.84
  volume_24h_usd: 502476.643789
  volume_cumulative_usd: 703327.049373
  arbitration_model: "uma_oracle"
  resolves_at: "2028-01-01T04:59:00Z"
bullets:
  - "Polymarket prices Iran leadership change by end of 2027 at 84%, market treats it as near-base-case."
  - "24h volume of $502K represents 71% of all-time, making this one of the most capital-dense sessions on record for this contract."
  - "Broad 2027 window and elevated existing probability pull fresh capital as near-term contracts (see Feb, Mar) gain traction."
  - "Resolves December 31, 2027."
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
      poly_vol_24h_usd: 502476.643789
sources:
  - label: "ClearMarket market record: Iran leadership change by...?"
    url: "https://clearmarket.fyi/events/iran-leadership-change-by"
    retrieved_at: "2027-01-02T07:48:39+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

The 71% all-time volume print at 84% odds tells desks that directional conviction on Iranian leadership change is firming across the term structure, with liquidity clustering in the year-end contract as the reference anchor.
