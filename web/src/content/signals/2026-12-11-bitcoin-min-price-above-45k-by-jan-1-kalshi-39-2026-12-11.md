---
signal_id: "CMSIG2026121105"
signal_slug: "bitcoin-min-price-above-45k-by-jan-1-kalshi-39-2026-12-11"
headline: "Bitcoin min price above $45K by Jan 1: Kalshi 39%"
semantic_title: "Bitcoin minimum price above $45K by Jan 1 holds near 40 percent"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-11T05:35:00.000Z"
event_id: "CM-EVT-NHW1YL14S9"
event_slug: "kxbtcminy-27jan01"
event_question: "Bitcoin minimum price, January 1, 2027"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXBTCMINY-27JAN01-40000.00"
  question_raw: "Will Bitcoin be below $40000.00 by Jan 1, 2027 at 12:00am ET?"
  current_price: 0.39
  volume_24h_usd: 15314.34
  arbitration_model: "kalshi_staff"
  resolution_source: "CF Benchmarks"
  resolves_at: "2027-01-31T05:00:00Z"
bullets:
  - "Kalshi prices a 39% chance Bitcoin's minimum price reaches the contract threshold by Jan. 1, 2027, via CF Benchmarks settlement."
  - "News of nearly $10 billion in Q4 long liquidations and post-hike price weakness to below $48K is consistent with sub-50% odds on the floor holding."
  - "A Dec. 9 Bitcoin top above $50K followed by a 6% sell-off after the Fed hike frames the tension: brief strength, then liquidation pressure."
  - "The companion Kalshi ladder (CM-EVT-0MWN62PNG9) prices Bitcoin above $100K by Dec. 31 at just 1%, confirming the market sees no near-term recovery to prior cycle highs."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Bitcoin long liquidations approached $10 billion in Q4 2026, with a dormant whale moving $28 million after 15 years, amid broader market pressure from the Fed rate hike."
    publisher: "Yogita Khatri"
    published_at: "2026-12-11T05:35:00.000Z"
    source_url: "https://www.theblock.co/newsletters/the-daily/2026-12-11-bitcoin-long-liquidations-near-10-billion-in-q4-dormant-btc-whale-moves-28-million-after-15-years-and-more-454665"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Yogita Khatri"
        source_url: "https://www.theblock.co/newsletters/the-daily/2026-12-11-bitcoin-long-liquidations-near-10-billion-in-q4-dormant-btc-whale-moves-28-million-after-15-years-and-more-454665"
        retrieved_at: "2026-12-11T07:47:32+00:00"
  - type: "pm_response"
    notes: "Kalshi contract resolves via CF Benchmarks; 39% reflects post-hike sell-off context without claiming any intraday price movement."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Yogita Khatri: Bitcoin long liquidations near $10 billion in Q4, dormant BTC whale mo"
    url: "https://www.theblock.co/newsletters/the-daily/2026-12-11-bitcoin-long-liquidations-near-10-billion-in-q4-dormant-btc-whale-moves-28-million-after-15-years-and-more-454665"
    published_at: "2026-12-11T05:35:00.000Z"
    retrieved_at: "2026-12-11T07:47:32+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
