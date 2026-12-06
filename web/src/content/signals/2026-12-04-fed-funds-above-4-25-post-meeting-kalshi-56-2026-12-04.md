---
signal_id: "CMSIG2026120402"
signal_slug: "fed-funds-above-4-25-post-meeting-kalshi-56-2026-12-04"
headline: "Fed funds above 4.25% post-meeting: Kalshi 56%"
semantic_title: "Rate above 4.25% stays a near-coin-flip after December meeting"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-04T16:28:28.000Z"
event_id: "CM-EVT-KWX3HB7XG9"
event_slug: "kxfed-27apr"
event_question: "Fed funds upper bound above 4.25%, December 2026"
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
  - "Kalshi ladder prices 56% odds the Fed funds upper bound ends above 4.25% following this week's meeting, effectively a coin flip."
  - "All strikes below 4.25% price at 93-99%, confirming near-certainty the rate stays above 3.75%; the uncertainty is entirely at the top rung."
  - "The 56% at 4.25% and above contrasts with the companion ladder (CM-EVT-MR57HVWJT3) showing only 2% above 4.25%, suggesting this contract may resolve on a later or broader horizon."
  - "Kalshi contract resolves via Federal Reserve official policy announcement; the 56% is the only genuinely contested strike in the full distribution."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "The Fed's final 2026 meeting arrives amid mixed signals from hot inflation and an unexpected November jobs loss."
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
    notes: "Kalshi ladder; the near-binary split at the 4.25% rung is the sole live risk in an otherwise settled distribution."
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
