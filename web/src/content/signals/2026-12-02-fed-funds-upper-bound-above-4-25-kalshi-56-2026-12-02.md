---
signal_id: "CMSIG2026120202"
signal_slug: "fed-funds-upper-bound-above-4-25-kalshi-56-2026-12-02"
headline: "Fed funds upper bound above 4.25%: Kalshi 56%"
semantic_title: "Fed funds above 4.25 percent sits near 50-50 after Warsh"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-02T23:00:47.000Z"
event_id: "CM-EVT-KWX3HB7XG9"
event_slug: "kxfed-27apr"
event_question: "Fed funds upper bound (Warsh-era meeting)"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-27APR-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Apr 28, 2027 meeting?"
  current_price: 0.56
  volume_24h_usd: 0.0
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2027-05-05T18:05:00Z"
bullets:
  - "Kalshi ladder puts 56% odds on the federal funds upper bound exceeding 4.25%, with 98% above 4.00%, implying the market sees 4.00-4.25% as the most probable range."
  - "Warsh's hawkish debut is consistent with pricing above 4.00%, but the 56% at 4.25% shows the market has not fully committed to a hike above current levels."
  - "A companion Kalshi ladder (CM-EVT-MR57HVWJT3) prices only 4% above 4.25% for a near-term meeting, suggesting the 56% reading reflects a later horizon with more hike uncertainty."
  - "Resolution: Federal Reserve official rate announcement; the ladder settles at the actual upper bound of the fed funds target range following the relevant FOMC meeting."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "New Fed Chair Kevin Warsh reaffirmed a commitment to the 2% inflation target and tighter messaging at his first FOMC meeting, signaling higher-for-longer rates."
    publisher: "bankoftexas.com"
    published_at: "2026-12-02T23:00:47.000Z"
    source_url: "https://www.bankoftexas.com/insights/articles/by-the-numbers_061926"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "bankoftexas.com"
        source_url: "https://www.bankoftexas.com/insights/articles/by-the-numbers_061926"
        retrieved_at: "2026-12-04T07:47:49+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder implies a 4.00-4.25% range as most likely, with a meaningful but sub-majority 56% chance of a move above 4.25%."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "bankoftexas.com: By the Numbers: Warsh signals higher-for-longer rates"
    url: "https://www.bankoftexas.com/insights/articles/by-the-numbers_061926"
    published_at: "2026-12-02T23:00:47.000Z"
    retrieved_at: "2026-12-04T07:47:49+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
