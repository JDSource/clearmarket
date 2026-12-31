---
signal_id: "CMSIG20261231VS07"
signal_slug: "will-the-gold-close-price-be-above-3486-vol-23307"
headline: "Gold above $3,487 today: 97% on $23K surge"
semantic_title: "Gold above $3,487 on Dec 31 close holds near certainty"
telemetry: "97% · $23K 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-31T07:48:32+00:00"
event_id: "CM-EVT-23PXVT0PK3"
event_slug: "kxgoldmon-26dec3117"
event_question: "Will the gold close price be above 3606.99 USD/t.oz on December 31, 2026 at 5:00 PM EST?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXGOLDMON-26DEC3117-T3486.99"
  question_raw: "Will the gold close price be above 3486.99 USD/t.oz on December 31, 2026 at 5:00 PM EST?"
  current_price: 0.97
  volume_24h_usd: 23307.48
  volume_cumulative_usd: 35658.02
  arbitration_model: "kalshi_staff"
  resolves_at: "2026-12-31T22:00:00Z"
bullets:
  - "Kalshi prices gold closing above $3,486.99/t.oz today at 97%, settlement is effectively priced in."
  - "$23K in 24h is 65% of all-time volume, the contract draws most of its lifetime activity on resolution day."
  - "Same-day expiry and spot gold levels above the strike are pulling in arbitrage and settlement flow."
  - "Resolves at 5:00 PM today, Dec 31, 2026 against the official gold close."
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
      kalshi_vol_24h_usd: 23307.48
sources:
  - label: "ClearMarket market record: Will the gold close price be above 3606.99 USD/t.oz on "
    url: "https://clearmarket.fyi/events/kxgoldmon-26dec3117"
    retrieved_at: "2026-12-31T07:48:32+00:00"
field_provenance:
  pm_data: "kalshi_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 97% price on a same-day expiry contract absorbing 65% of its lifetime volume is a pure settlement flow signal, desks should treat this as a real-time confirmation that spot gold is trading well above $3,487 into the year-end close, relevant for mark-to-market and commodity overlay books.
