---
signal_id: "CMSIG2026120401"
signal_slug: "fed-funds-upper-bound-above-4-25-kalshi-ladder-62-2026-12-04"
headline: "Fed funds upper bound above 4.25%: Kalshi ladder 62%"
semantic_title: "Fed funds above 4.25 percent stays near 50-50 odds"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-04T14:40:37.000Z"
event_id: "CM-EVT-KWX3HB7XG9"
event_slug: "kxfed-27apr"
event_question: "Fed funds upper bound after next meeting"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-27APR-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Apr 28, 2027 meeting?"
  current_price: 0.62
  volume_24h_usd: 1.24
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2027-05-05T18:05:00Z"
bullets:
  - "Kalshi ladder puts 62% odds on the fed funds upper bound landing above 4.25%, implying a 25bp hike is live but far from certain."
  - "Reuters consensus calls a hike next week; market at 62% is broadly consistent but reflects jobs-miss uncertainty trimming conviction."
  - "The same ladder prices 97% above 4.00%, pinning a move to at least 4.25% as the base case with the tail at 4.50%+ near zero."
  - "A companion Kalshi contract on a cut greater than 25bp this year sits at just 1%, confirming no easing scenario is priced."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Reuters reports the Fed is expected to hike next week despite a surprise November jobs miss, with two more hikes projected for 2027."
    publisher: "investing.com"
    published_at: "2026-12-04T14:40:37.000Z"
    source_url: "https://www.investing.com/news/economy-news/fed-seen-sticking-to-rate-hike-next-week-5067579"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "investing.com"
        source_url: "https://www.investing.com/news/economy-news/fed-seen-sticking-to-rate-hike-next-week-5067579"
        retrieved_at: "2026-12-07T07:47:57+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder resolution via Federal Reserve announcement; the 4.25% strike at 62% is the pivotal level for the December meeting outcome."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "investing.com: Fed rate hike seen next week, with two on tap in 2027 By Reuters"
    url: "https://www.investing.com/news/economy-news/fed-seen-sticking-to-rate-hike-next-week-5067579"
    published_at: "2026-12-04T14:40:37.000Z"
    retrieved_at: "2026-12-07T07:47:57+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
