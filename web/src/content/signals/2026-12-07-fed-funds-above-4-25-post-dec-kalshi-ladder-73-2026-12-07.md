---
signal_id: "CMSIG2026120702"
signal_slug: "fed-funds-above-4-25-post-dec-kalshi-ladder-73-2026-12-07"
headline: "Fed funds above 4.25% post-Dec: Kalshi ladder 73%"
semantic_title: "Rate above 4.25% after December meeting stays short odds"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-07T20:10:54.000Z"
event_id: "CM-EVT-KWX3HB7XG9"
event_slug: "kxfed-27apr"
event_question: "Federal funds upper bound above 4.25%"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-27APR-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Apr 28, 2027 meeting?"
  current_price: 0.73
  volume_24h_usd: 101.74
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2027-05-05T18:05:00Z"
bullets:
  - "Kalshi ladder puts 73% probability on the federal funds upper bound exceeding 4.25% following the December 2026 meeting, with near-certainty at all lower rungs."
  - "The AP story signals the Fed will telegraph further hikes, and the 73% reading at the 4.25% strike suggests markets price meaningful but not certain odds of an overshoot beyond the consensus 25bp hike."
  - "Pairing with CM-EVT-MR57HVWJT3: that ladder shows 98% above 4.00% but only 2% above 4.25%, suggesting this ladder captures a forward-looking or different meeting horizon at the 4.25% level."
  - "Resolution via Federal Reserve announcement; the 27% tail at this strike reflects residual uncertainty about the precise post-meeting upper bound target."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "The AP reports the Fed is nearly certain to hike this week and will likely signal at least one additional hike in 2027 as inflation remains persistently high."
    publisher: "Christopher Rugaber"
    published_at: "2026-12-07T20:10:54.000Z"
    source_url: "https://apnews.com/article/federal-reserve-inflation-trump-f0124787a6628befee2be98e9ec5fd77"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Christopher Rugaber"
        source_url: "https://apnews.com/article/federal-reserve-inflation-trump-f0124787a6628befee2be98e9ec5fd77"
        retrieved_at: "2026-12-08T07:47:53+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder; 73% at the 4.25% strike is the key inflection point in an otherwise fully priced lower distribution."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Christopher Rugaber: Fed interest rate hike anticipated with inflation remaining stubbornly"
    url: "https://apnews.com/article/federal-reserve-inflation-trump-f0124787a6628befee2be98e9ec5fd77"
    published_at: "2026-12-07T20:10:54.000Z"
    retrieved_at: "2026-12-08T07:47:53+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
