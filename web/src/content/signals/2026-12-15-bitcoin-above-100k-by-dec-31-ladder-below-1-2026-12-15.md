---
signal_id: "CMSIG2026121505"
signal_slug: "bitcoin-above-100k-by-dec-31-ladder-below-1-2026-12-15"
headline: "Bitcoin above $100K by Dec 31: ladder below 1%"
semantic_title: "Bitcoin above $100K by year-end priced as near-zero"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-15T08:38:32.000Z"
event_id: "CM-EVT-0MWN62PNG9"
event_slug: "kxbtcmaxy-26dec31"
event_question: "Bitcoin price by Dec 31, 2026"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXBTCMAXY-26DEC31-99999.99"
  question_raw: "Will Bitcoin be above $99,999.99 by Dec 31, 2026 at 11:59 PM ET?"
  current_price: 0.01
  volume_24h_usd: 1.74
  arbitration_model: "kalshi_staff"
  resolution_source: "CF Benchmarks"
  resolves_at: "2027-01-31T04:59:00Z"
bullets:
  - "Ladder places 1% or less on Bitcoin exceeding $99,999 at any strike from $100K to $200K by Dec 31, 2026."
  - "Bitcoin at $44,000 is roughly 55% below the $100K threshold -- the near-zero market pricing reflects the magnitude of recovery required in just over two weeks."
  - "Trading volume on this contract surged 38x day-over-day, signaling significant fresh attention to the year-end Bitcoin price question after the latest drop."
  - "Resolution via observed Bitcoin price on Dec 31 at 11:59 PM ET; the compressed timeline makes any recovery to $100K essentially impossible per the market."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Bitcoin slid to $44,000 amid an equities selloff, Fed rate fears, and year-end tax-loss harvesting, sitting roughly 55% below the $100,000 strike."
    publisher: "Timmy Shen"
    published_at: "2026-12-15T08:38:32.000Z"
    source_url: "https://www.theblock.co/news/markets/2026-12-15-bitcoin-slides-44000-etf-outflows-455411"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Timmy Shen"
        source_url: "https://www.theblock.co/news/markets/2026-12-15-bitcoin-slides-44000-etf-outflows-455411"
        retrieved_at: "2026-12-16T07:47:42+00:00"
  - type: "pm_response"
    notes: "Ladder contract at sub-1% across all strikes above $100K captures the market's view that Bitcoin's bear run, described as potentially the worst since 2015, forecloses a year-end recovery."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Timmy Shen: Bitcoin slides to $44,000 amid equities selloff and year-end tax-loss"
    url: "https://www.theblock.co/news/markets/2026-12-15-bitcoin-slides-44000-etf-outflows-455411"
    published_at: "2026-12-15T08:38:32.000Z"
    retrieved_at: "2026-12-16T07:47:42+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
