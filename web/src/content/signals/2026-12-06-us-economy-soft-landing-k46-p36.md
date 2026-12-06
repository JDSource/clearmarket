---
signal_id: "CMSIG20261206DV00"
signal_slug: "us-economy-soft-landing-k46-p36"
headline: "U.S. economy 'good' by end-2026: Kalshi 46% vs Polymarket 37%"
semantic_title: "2026 economy outlook carries a premium across venues"
telemetry: "Polymarket 37% vs Kalshi 46%"
category_tag: "CROSS_VENUE_DIVERGENCE"
detection_path: "cross_venue_divergence"
pre_news_classification: "concurrent"
published_at: "2026-12-06T07:48:43+00:00"
event_id: "CM-EVT-ZRG5DFDMZ8"
event_slug: "kxeconpath-26"
event_question: "State of the economy at the end of 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x50e3ee8f93a464d04ea2cea6efff45c902f43642aedbf43f7afdc899e10f71d8"
  question_raw: "Will the US economy be in a soft landing at the end of 2026?"
  current_price: 0.369
  volume_cumulative_usd: 72521.80790700001
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-31T00:00:00Z"
related_markets:
  - platform: "kalshi"
    platform_market_id: "KXECONPATH-26-SOFT"
    question_raw: "State of the economy at the end of 2026?"
    current_price: 0.462
bullets:
  - "Kalshi prices the claim at 46%, Polymarket at 37%, a 9pp gap on the same question."
  - "Kalshi sits higher with lighter volume; Polymarket holds the lower price on roughly 50% more cumulative activity."
  - "Deeper Polymarket liquidity may reflect a broader, more skeptical crowd; Kalshi's smaller pool could be skewed by concentrated positioning."
  - "Resolution hinges on how 'good' economy is defined, subjective criteria risk splitting graders and amplifying venue-level interpretation differences."
atomic_claims:
  - type: "cross_venue_spread"
    provenance: "CM cross-venue link (question_id CMX-534611296D); prices direct from venue APIs"
    field_provenance:
      kalshi_price:
        tier: "direct"
        method: "kalshi_api"
      poly_price:
        tier: "direct"
        method: "polymarket_clob_api"
      divergence_pp:
        tier: "derived"
        method: "arithmetic"
        inputs: ["kalshi_price", "poly_price"]
    liquidity_context:
      kalshi_vol_24h_usd: 513.91
      poly_vol_24h_usd: 84.19
sources:
  - label: "ClearMarket cross-venue record: State of the economy at the end of 2026?"
    url: "https://clearmarket.fyi/compare/us-economy-soft-landing-y-2026"
    retrieved_at: "2026-12-06T07:48:43+00:00"
field_provenance:
  pm_data: "kalshi_api, polymarket_clob_api"
  editorial_judgment: "cm_signal_llm_judge"
---

A 9pp spread on a subjectively resolved macro claim suggests desks should treat the Polymarket print as the more liquidity-tested reference while flagging that ambiguous resolution language is likely sustaining the gap.
