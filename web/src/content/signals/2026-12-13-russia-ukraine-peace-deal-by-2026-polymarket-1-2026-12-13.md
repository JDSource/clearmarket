---
signal_id: "CMSIG2026121305"
signal_slug: "russia-ukraine-peace-deal-by-2026-polymarket-1-2026-12-13"
headline: "Russia-Ukraine peace deal by 2026: Polymarket 1%"
semantic_title: "Russia-Ukraine peace agreement by 2026 remains a long shot"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-13T02:05:27.000Z"
event_id: "CM-EVT-66S3LD3901"
event_slug: "russia-x-ukraine-peace-parlay"
event_question: "Will Russia and Ukraine reach a peace agreement by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x1fb51c9398ae0f164de29cfe3d53f291d4b953145c73a524135b35fb03fa6534"
  question_raw: "Russia x Ukraine Peace Parlay"
  current_price: 0.011
  volume_24h_usd: 1368.769273
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices 1% on Russia and Ukraine reaching a peace agreement by end of 2026, via uma_oracle resolution."
  - "Despite Trump's active pressure campaign and G20 diplomatic activity, the market is not moving from near-zero odds on a formal agreement this year."
  - "The ceasefire contract (CM-EVT-2089XJ01Y3) also prices at 2%, and the territorial cession contract (CM-EVT-XP7FFT2MC9) at 1%, forming a consistent low-probability suite across all Ukraine war resolution paths."
  - "Resolution via uma_oracle requires a verifiable signed peace agreement before the December 31, 2026 deadline."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Trump pressed Zelenskyy to make a deal on the eve of the G20 summit, while Zelenskyy urged allies not to welcome Russia back internationally."
    publisher: "Steve Holland"
    published_at: "2026-12-13T02:05:27.000Z"
    source_url: "https://www.japantimes.co.jp/news/2026/12/13/world/politics/trump-g20-zelenskyy-peace-deal/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Steve Holland"
        source_url: "https://www.japantimes.co.jp/news/2026/12/13/world/politics/trump-g20-zelenskyy-peace-deal/"
        retrieved_at: "2026-12-14T07:47:29+00:00"
  - type: "pm_response"
    notes: "Polymarket contract resolves via uma_oracle; pricing is consistent across the full suite of Ukraine war outcome markets, all at or near 1-2%."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Steve Holland: Trump, on eve of G20 summit, urges Zelenskyy to agree to peace deal -"
    url: "https://www.japantimes.co.jp/news/2026/12/13/world/politics/trump-g20-zelenskyy-peace-deal/"
    published_at: "2026-12-13T02:05:27.000Z"
    retrieved_at: "2026-12-14T07:47:29+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
