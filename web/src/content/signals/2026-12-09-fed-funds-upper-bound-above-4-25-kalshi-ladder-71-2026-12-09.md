---
signal_id: "CMSIG2026120903"
signal_slug: "fed-funds-upper-bound-above-4-25-kalshi-ladder-71-2026-12-09"
headline: "Fed funds upper bound above 4.25%: Kalshi ladder 71%"
semantic_title: "Fed funds above 4.25 percent builds to 71 percent odds"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-09T07:53:00.000Z"
event_id: "CM-EVT-5P6C5JFKT9"
event_slug: "kxfed-27jan"
event_question: "Fed funds upper bound (forward horizon)"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-27JAN-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Jan 27, 2027 meeting?"
  current_price: 0.71
  volume_24h_usd: 364.85
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2027-02-03T19:05:00Z"
bullets:
  - "Kalshi ladder prices 71% that the fed funds upper bound will exceed 4.25%, implying the next hike is likely but not yet fully locked in."
  - "AP reporting of the unanimous hike to 4.00%-4.25% and signals of further increases supports a majority probability on clearing 4.25%."
  - "The 14-point gap between this ladder (71%) and CM-EVT-KWX3HB7XG9 (85%) on the same 4.25% threshold points to timeline uncertainty across the two contracts."
  - "Resolution depends on subsequent Federal Reserve announcements; the 2027 hike path signaled by Warsh would be the mechanism to push the upper bound past 4.25%."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Multiple news outlets confirmed the Fed raised its benchmark rate to the 4.00%-4.25% range and signaled more hikes despite Trump's pressure."
    publisher: "Luena Rodriguez-Feo Vileira, Michael Warren, Aisha I. Jefferson, Nell Clark"
    published_at: "2026-12-09T07:53:00.000Z"
    source_url: "https://apnews.com/live/trump-rubio-congress-politics-news-updates-12-9-2026"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Luena Rodriguez-Feo Vileira, Michael Warren, Aisha I. Jefferson, Nell Clark"
        source_url: "https://apnews.com/live/trump-rubio-congress-politics-news-updates-12-9-2026"
        retrieved_at: "2026-12-11T07:47:32+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder; gap versus sister contract suggests different resolution horizons are driving the spread."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Luena Rodriguez-Feo Vileira, Michael Warren, Aisha I. Jefferson, Nell Clark: Federal Reserve lifts key interest rate | AP News"
    url: "https://apnews.com/live/trump-rubio-congress-politics-news-updates-12-9-2026"
    published_at: "2026-12-09T07:53:00.000Z"
    retrieved_at: "2026-12-11T07:47:32+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
