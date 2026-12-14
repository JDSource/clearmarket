---
signal_id: "CMSIG2026121208"
signal_slug: "satoshi-moves-bitcoin-in-2026-polymarket-2-2026-12-12"
headline: "Satoshi moves Bitcoin in 2026: Polymarket 2%"
semantic_title: "Satoshi moving Bitcoin in 2026 stays near zero odds"
telemetry: "Polymarket 2%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-12T05:40:00.000Z"
event_id: "CM-EVT-3030994QH5"
event_slug: "will-satoshi-move-any-bitcoin-in-2026"
event_question: "Will Satoshi move any Bitcoin in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x3b0107a80edd066fe987784d7ab5963c177888433efbec10689951c17320606c"
  question_raw: "Will Satoshi move any Bitcoin in 2026?"
  current_price: 0.016
  volume_24h_usd: 76281.975812
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-01T05:00:00Z"
bullets:
  - "Polymarket prices 2% on Satoshi moving any Bitcoin in 2026, via uma_oracle resolution."
  - "The Ledger flaw news and BitGo CEO commentary on a hypothetical Satoshi dump drew media attention, but the prediction market holds near zero on an actual Satoshi movement this year."
  - "Nearly $1 billion in Bitcoin moved from dormant decade-old addresses this week (Story 33), a related migration event that falls short of Satoshi-linked wallet activity by all available evidence."
  - "Resolution via uma_oracle requires confirmed on-chain movement from wallets attributable to Satoshi Nakamoto before December 31, 2026."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Ledger confirmed a Bitcoin app security flaw, and BitGo's CEO said Bitcoin would recover quickly from any Satoshi coin dump, amid broader crypto market volatility."
    publisher: "Yogita Khatri"
    published_at: "2026-12-12T05:40:00.000Z"
    source_url: "https://www.theblock.co/newsletters/the-daily/2026-12-12-ledger-confirms-bitcoin-app-flaw-bitgo-ceo-a-satoshi-coin-dump-more-crypto-news-455016"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Yogita Khatri"
        source_url: "https://www.theblock.co/newsletters/the-daily/2026-12-12-ledger-confirms-bitcoin-app-flaw-bitgo-ceo-a-satoshi-coin-dump-more-crypto-news-455016"
        retrieved_at: "2026-12-14T07:47:29+00:00"
  - type: "pm_response"
    notes: "Polymarket contract resolves via uma_oracle; the 2% price reflects the market's view that the Ledger security story and dormant-wallet migrations are unrelated to Satoshi-linked addresses."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Yogita Khatri: Ledger confirms Bitcoin app flaw, BitGo CEO on a Satoshi coin dump, an"
    url: "https://www.theblock.co/newsletters/the-daily/2026-12-12-ledger-confirms-bitcoin-app-flaw-bitgo-ceo-a-satoshi-coin-dump-more-crypto-news-455016"
    published_at: "2026-12-12T05:40:00.000Z"
    retrieved_at: "2026-12-14T07:47:29+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
