---
signal_id: "CMSIG2026120401"
signal_slug: "fed-funds-upper-bound-at-4-0-4-25-kalshi-ladder-2026-12-04"
headline: "Fed funds upper bound at 4.0-4.25%: Kalshi ladder"
semantic_title: "Fed funds upper bound stays priced at 4.0-4.25% after meeting"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-04T16:28:28.000Z"
event_id: "CM-EVT-MR57HVWJT3"
event_slug: "kxfed-26dec"
event_question: "Fed funds rate upper bound, December 2026 meeting"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-26DEC-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Dec 9, 2026 meeting?"
  current_price: 0.02
  volume_24h_usd: 147.24
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2026-12-16T19:05:00Z"
bullets:
  - "Kalshi ladder prices the Fed funds upper bound squarely in the 4.0-4.25% range: 98% above 4.0%, collapsing to 2% above 4.25%."
  - "Market is consistent with a hold at 4.0-4.25%: despite sticky inflation headlines, no hike signal is priced above 4.25%."
  - "The knife-edge at 4.25%, from 98% to 2%, signals near-certainty of a hold, not a hike, at this meeting."
  - "A companion Kalshi contract (CM-EVT-RWRZ1R3SD6) puts just 1% on a cut greater than 25 basis points this year, confirming no easing is priced either."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "The Federal Reserve holds its final rate meeting of the year as stubbornly hot inflation and a weak jobs market send conflicting signals."
    publisher: "Damian J. Troise"
    published_at: "2026-12-04T16:28:28.000Z"
    source_url: "https://apnews.com/article/inflation-fed-interest-rates-home-sales-cc2e8f5783d96fd7e7a75d716bf09f0d"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Damian J. Troise"
        source_url: "https://apnews.com/article/inflation-fed-interest-rates-home-sales-cc2e8f5783d96fd7e7a75d716bf09f0d"
        retrieved_at: "2026-12-06T07:47:37+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder resolution via Federal Reserve announcement; the sharp 96-point drop at the 4.25% strike is the decisive tell."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Damian J. Troise: The Federal Reserve updates its interest rate policy amid inflation an"
    url: "https://apnews.com/article/inflation-fed-interest-rates-home-sales-cc2e8f5783d96fd7e7a75d716bf09f0d"
    published_at: "2026-12-04T16:28:28.000Z"
    retrieved_at: "2026-12-06T07:47:37+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
