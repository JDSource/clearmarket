---
signal_id: "CMSIG2026121207"
signal_slug: "satoshi-moves-bitcoin-in-2026-polymarket-2-2026-12-12"
headline: "Satoshi moves Bitcoin in 2026: Polymarket 2%"
semantic_title: "Satoshi moving Bitcoin in 2026 stays a long shot"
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
  volume_24h_usd: 233152.847406
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-01T05:00:00Z"
bullets:
  - "Polymarket prices only 2% on Satoshi moving any Bitcoin in 2026, via contract CM-EVT-3030994QH5."
  - "The dormant whale movement and BitGo CEO commentary renewed Satoshi speculation, but the Polymarket contract is unmoved, a known dormant whale is not Satoshi."
  - "The BitGo CEO's comment implicitly frames a Satoshi dump as a tail risk rather than an imminent event, consistent with the 2% pricing."
  - "Resolution via UMA oracle; would require movement from wallets cryptographically linked to Satoshi Nakamoto, the whale move reported does not meet that standard."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "BitGo CEO said Bitcoin would recover 'pretty fast' from a hypothetical Satoshi coin dump, as a dormant Bitcoin whale separately moved $28 million after 15 years."
    publisher: "Yogita Khatri"
    published_at: "2026-12-12T05:40:00.000Z"
    source_url: "https://www.theblock.co/newsletters/the-daily/2026-12-12-ledger-confirms-bitcoin-app-flaw-bitgo-ceo-a-satoshi-coin-dump-more-crypto-news-455016"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Yogita Khatri"
        source_url: "https://www.theblock.co/newsletters/the-daily/2026-12-12-ledger-confirms-bitcoin-app-flaw-bitgo-ceo-a-satoshi-coin-dump-more-crypto-news-455016"
        retrieved_at: "2026-12-12T07:47:39+00:00"
  - type: "pm_response"
    notes: "Polymarket contract CM-EVT-3030994QH5 at 2% treats dormant whale activity as unrelated to Satoshi wallet movement."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Yogita Khatri: Ledger confirms Bitcoin app flaw, BitGo CEO on a Satoshi coin dump, an"
    url: "https://www.theblock.co/newsletters/the-daily/2026-12-12-ledger-confirms-bitcoin-app-flaw-bitgo-ceo-a-satoshi-coin-dump-more-crypto-news-455016"
    published_at: "2026-12-12T05:40:00.000Z"
    retrieved_at: "2026-12-12T07:47:39+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
