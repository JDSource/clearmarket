---
signal_id: "CMSIG2026121601"
signal_slug: "fed-funds-above-4-25-kalshi-ladder-91-2026-12-16"
headline: "Fed funds above 4.25%: Kalshi ladder 91%"
semantic_title: "Fed funds above 4.25% stays heavily favored"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-16T22:08:44.000Z"
event_id: "CM-EVT-KWX3HB7XG9"
event_slug: "kxfed-27apr"
event_question: "Fed funds upper bound post-next meeting"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-27APR-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Apr 28, 2027 meeting?"
  current_price: 0.91
  volume_24h_usd: 273.72
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2027-05-05T18:05:00Z"
bullets:
  - "Kalshi ladder prices 91% odds the federal funds upper bound stays above 4.25%, with 96% above 4.00% and near-certainty above 3.00%."
  - "Hammack's hawkish signal is consistent with the ladder pricing: the market already has rate hikes deeply embedded, leaving little to reprice."
  - "The distribution shows no meaningful probability of a sharp reversal, the tail below 4.00% prices at just 4%."
  - "Compare the companion Kalshi ladder CM-EVT-5P6C5JFKT9: that series puts only 79% above 4.25%, signaling some timeline uncertainty across different meeting horizons."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Cleveland Fed President Beth Hammack signaled more rate hikes are coming as inflation remains stubborn, one week after voting to raise rates."
    publisher: "John Kosich"
    published_at: "2026-12-16T22:08:44.000Z"
    source_url: "https://www.news5cleveland.com/news/local-news/cleveland-metro/cleveland-feds-hammack-signals-more-rate-hikes-as-inflation-remains-stubborn"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "John Kosich"
        source_url: "https://www.news5cleveland.com/news/local-news/cleveland-metro/cleveland-feds-hammack-signals-more-rate-hikes-as-inflation-remains-stubborn"
        retrieved_at: "2026-12-17T07:47:39+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder contract; resolution via Federal Reserve rate decision announcement."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "John Kosich: Cleveland Fed's Hammack signals more rate hikes as inflation remains s"
    url: "https://www.news5cleveland.com/news/local-news/cleveland-metro/cleveland-feds-hammack-signals-more-rate-hikes-as-inflation-remains-stubborn"
    published_at: "2026-12-16T22:08:44.000Z"
    retrieved_at: "2026-12-17T07:47:39+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
