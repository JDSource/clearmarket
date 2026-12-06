---
signal_id: "CMSIG20261206VS00"
signal_slug: "will-satoshi-move-any-bitcoin-in-2026-vol-10622688"
headline: "Satoshi moves BTC in 2026: 6% on $10.6M surge"
semantic_title: "Traders pile into Satoshi staying silent through 2026"
telemetry: "6% · $10.6M 24h"
category_tag: "VOLUME_SPIKE"
detection_path: "volume_spike"
pre_news_classification: "pre_news"
published_at: "2026-12-06T07:48:20+00:00"
event_id: "CM-EVT-3030994QH5"
event_slug: "will-satoshi-move-any-bitcoin-in-2026"
event_question: "Will Satoshi move any Bitcoin in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x3b0107a80edd066fe987784d7ab5963c177888433efbec10689951c17320606c"
  question_raw: "Will Satoshi move any Bitcoin in 2026?"
  current_price: 0.062
  volume_24h_usd: 10622688.383428002
  volume_cumulative_usd: 18215107.512990996
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-01T05:00:00Z"
bullets:
  - "Market prices only a 6% chance any Satoshi-era coins move before year-end, treating the wallets as permanently dormant."
  - "$10.6M traded in 24h represents 58% of all-time volume, the largest single-day commitment this contract has ever seen."
  - "Late-year deadline focus with 25 days left in 2026 is pulling fresh capital to lock in the near-certain 'no' side."
  - "Resolves Dec 31, 2026; any on-chain movement from known Satoshi wallets triggers a YES."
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
      poly_vol_24h_usd: 10622688.383428002
sources:
  - label: "ClearMarket market record: Will Satoshi move any Bitcoin in 2026?"
    url: "https://clearmarket.fyi/events/will-satoshi-move-any-bitcoin-in-2026"
    retrieved_at: "2026-12-06T07:48:20+00:00"
field_provenance:
  pm_data: "polymarket_api"
  editorial_judgment: "cm_signal_llm_judge"
---

The enormous volume concentration, more than half all-time flow in a single day, signals desks are using this as a high-conviction, short-duration yield trade on crypto's most-watched dormant addresses.
