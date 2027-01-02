---
signal_id: "CMSIG20270102VS02"
signal_slug: "will-trump-be-impeached-by-january-31-2-vol-187960"
headline: "Trump impeached by Jan 31: 13% on $188K surge"
semantic_title: "Trump impeachment by Jan 31 finds little support at 13%"
telemetry: "13% · $188K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2027-01-02T07:48:39+00:00"
event_id: "CM-EVT-64KY3VMH10"
event_slug: "will-trump-be-impeached-by-december-31-2026"
event_question: "Will Trump be impeached by...?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x425d12906b78a9dd0b49540154d774ee6c651d693967d3c79169028bca0c49c4"
  question_raw: "Will Trump be impeached by January 31, 2027?"
  current_price: 0.13
  volume_24h_usd: 187960.941682
  volume_cumulative_usd: 219979.737031
  arbitration_model: "uma_oracle"
  resolves_at: "2027-02-01T04:59:00Z"
bullets:
  - "Polymarket prices a Trump impeachment by January 31, 2027 at 13%, market assigns it unlikely within weeks."
  - "24h volume of $188K is a striking 85% of all-time, meaning this contract effectively opened and filled in one session."
  - "Short fuse, under 30 days to resolution, and a new Congress seating likely triggered speculative attention."
  - "Resolves January 31, 2027."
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
      poly_vol_24h_usd: 187960.941682
sources:
  - label: "ClearMarket market record: Will Trump be impeached by...?"
    url: "https://clearmarket.fyi/events/will-trump-be-impeached-by-december-31-2026"
    retrieved_at: "2027-01-02T07:48:39+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

An 85% all-time volume concentration into a 13% contract on a sub-30-day horizon tells desks this is active two-sided price discovery on a political tail, not a directional trade, watch for resolution-day volatility.
