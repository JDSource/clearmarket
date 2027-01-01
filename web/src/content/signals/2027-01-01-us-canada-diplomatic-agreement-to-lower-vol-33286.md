---
signal_id: "CMSIG20270101VS05"
signal_slug: "us-canada-diplomatic-agreement-to-lower-vol-33286"
headline: "US-Canada tariff deal Dec 31: 0% on $33K flow"
semantic_title: "US-Canada tariff deal by Dec 31 priced out at zero"
telemetry: "0% · $33K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-01T07:48:22+00:00"
event_id: "CM-EVT-TVQP2DR6C8"
event_slug: "us-canada-diplomatic-agreement-to-lower-tariffs-by-august-31"
event_question: "Will the US and Canada reach a diplomatic agreement to lower tariffs by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xc73321f9828303361b4e18b842c207d84864f6017f09ac50d145fd5fa8c9be2b"
  question_raw: "US-Canada diplomatic agreement to lower tariffs by December 31?"
  current_price: 0.001
  volume_24h_usd: 33286.471538
  volume_cumulative_usd: 105390.287266
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-01T04:59:00Z"
bullets:
  - "Market is at 0%, no diplomatic tariff agreement between the US and Canada materialized by the deadline."
  - "24h volume of $33K is 32% of all-time handle, driven by year-end settlement as the December 31 window closes."
  - "Failure to reach 0% → any deal means North American trade friction persists entering 2027."
  - "Contract resolves NO, volume is exit and settlement flow, not new speculation."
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
      poly_vol_24h_usd: 33286.471538
sources:
  - label: "ClearMarket market record: Will the US and Canada reach a diplomatic agreement to "
    url: "https://clearmarket.fyi/events/us-canada-diplomatic-agreement-to-lower-tariffs-by-august-31"
    retrieved_at: "2027-01-01T07:48:22+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A desk should read this as a clean NO resolution on US-Canada trade; the confirmed failure to agree by year-end is a live macro input for CAD positioning and North American supply chain models heading into 2027.
