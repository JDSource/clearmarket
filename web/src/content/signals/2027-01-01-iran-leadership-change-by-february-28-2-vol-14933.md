---
signal_id: "CMSIG20270101VS07"
signal_slug: "iran-leadership-change-by-february-28-2-vol-14933"
headline: "Iran leadership change Feb 28: 12% on $15K flow"
semantic_title: "Iran leadership change odds hold through a Feb 28 volume spike"
telemetry: "12% · $15K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-01T07:48:22+00:00"
event_id: "CM-EVT-TYRP27H901"
event_slug: "iran-leadership-change-by"
event_question: "Will there be a change in Iran's leadership by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5cf7a3d43884fb515f8896720ea1b25c606baa2d60f2cafb8a624116b4cc63ea"
  question_raw: "Iran leadership change by February 28, 2027?"
  current_price: 0.12
  volume_24h_usd: 14933.531358
  volume_cumulative_usd: 34874.468364
  arbitration_model: "uma_oracle"
  resolves_at: "2027-03-01T04:59:00Z"
bullets:
  - "Market prices 12% for the February 28 window, modestly higher than the 7% January 31 contract, reflecting extra time."
  - "24h volume of $15K is 43% of all-time handle, a concentrated burst relative to thin overall liquidity in this contract."
  - "Paired with the January 31 Iran contract (Spike 0), the term-structure suggests traders are stress-testing near-term regime risk."
  - "Resolves February 28, 2027, the probability gap between Jan and Feb contracts implies most risk is priced beyond January."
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
      poly_vol_24h_usd: 14933.531358
sources:
  - label: "ClearMarket market record: Will there be a change in Iran's leadership by 2026?"
    url: "https://clearmarket.fyi/events/iran-leadership-change-by"
    retrieved_at: "2027-01-01T07:48:22+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A desk should read the Jan/Feb Iran contract pair together: the 5-point probability step-up from 7% to 12% across one extra month implies the market sees February as the more credible window, worth monitoring for MENA risk positioning.
