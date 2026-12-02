---
signal_id: "CMSIG20261202VS03"
signal_slug: "will-republican-win-the-house-race-for-l-vol-20647"
headline: "Republican LA-05 House: 96% on $21K surge"
semantic_title: "Republican win in LA-05 House race holds at 96%"
telemetry: "96% · $21K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-02T07:48:33+00:00"
event_id: "CM-EVT-JH00NBV4W8"
event_slug: "kxhouserace-la05-26"
event_question: "Will there be a winner of the LA-05 House race by January 4, 2027?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXHOUSERACE-LA05-26-R"
  question_raw: "Will Republican win the House race for LA-05?"
  current_price: 0.96
  volume_24h_usd: 20647.78
  volume_cumulative_usd: 59283.68
  arbitration_model: "kalshi_staff"
  resolves_at: "2027-01-04T17:00:00Z"
bullets:
  - "Kalshi prices a Republican win at 96%, the race is treated as effectively decided."
  - "35% of all-time volume cleared in 24h, the highest share of any spike in this batch."
  - "Late-cycle volume into a near-settled race may reflect ballot-count progression or final certification news."
  - "Resolves on the certified winner of the Louisiana 5th Congressional District special or general election."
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
      kalshi_vol_24h_usd: 20647.78
sources:
  - label: "ClearMarket market record: Will there be a winner of the LA-05 House race by Janua"
    url: "https://clearmarket.fyi/events/kxhouserace-la05-26"
    retrieved_at: "2026-12-02T07:48:33+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 35% all-time volume burst into a 96% contract in a single day suggests the market is reacting to a concrete counting or certification development, making this worth flagging for political-risk desks tracking House composition.
