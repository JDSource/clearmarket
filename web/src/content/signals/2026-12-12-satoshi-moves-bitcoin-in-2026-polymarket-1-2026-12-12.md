---
signal_id: "CMSIG2026121208"
signal_slug: "satoshi-moves-bitcoin-in-2026-polymarket-1-2026-12-12"
headline: "Satoshi moves Bitcoin in 2026: Polymarket 1%"
semantic_title: "Satoshi moving Bitcoin in 2026 remains a long shot"
telemetry: "Polymarket 1%"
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
  current_price: 0.014
  volume_24h_usd: 46635.271927
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-01T05:00:00Z"
bullets:
  - "The Polymarket contract on Satoshi Nakamoto moving any Bitcoin in 2026 sits at 1%."
  - "Ledger's confirmed security flaw and quantum computing fears have raised the profile of dormant-wallet risk, but the market sees an actual Satoshi wallet move as near-impossible."
  - "A separate story this week flagged a dormant 15-year-old whale moving $28 million in BTC, which may have refreshed attention on this contract without shifting its probability."
  - "The companion Polymarket contract on Adam Back being confirmed as Satoshi by Dec. 31 sits at 3%, providing a cross-contract consistency check on the Satoshi narrative."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Ledger confirmed a Bitcoin app security flaw and the BitGo CEO commented that Bitcoin would recover quickly from a hypothetical Satoshi coin dump, amid growing cryptographic security concerns."
    publisher: "Yogita Khatri"
    published_at: "2026-12-12T05:40:00.000Z"
    source_url: "https://www.theblock.co/newsletters/the-daily/2026-12-12-ledger-confirms-bitcoin-app-flaw-bitgo-ceo-a-satoshi-coin-dump-more-crypto-news-455016"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Yogita Khatri"
        source_url: "https://www.theblock.co/newsletters/the-daily/2026-12-12-ledger-confirms-bitcoin-app-flaw-bitgo-ceo-a-satoshi-coin-dump-more-crypto-news-455016"
        retrieved_at: "2026-12-13T07:47:41+00:00"
  - type: "pm_response"
    notes: "Polymarket contract resolves via UMA oracle on any on-chain movement from wallets cryptographically attributed to Satoshi Nakamoto; year-end proximity further constrains resolution odds."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Yogita Khatri: Ledger confirms Bitcoin app flaw, BitGo CEO on a Satoshi coin dump, an"
    url: "https://www.theblock.co/newsletters/the-daily/2026-12-12-ledger-confirms-bitcoin-app-flaw-bitgo-ceo-a-satoshi-coin-dump-more-crypto-news-455016"
    published_at: "2026-12-12T05:40:00.000Z"
    retrieved_at: "2026-12-13T07:47:41+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
