---
signal_id: "CMSIG2026112901"
signal_slug: "fed-funds-upper-bound-seen-4-0-4-25-kalshi-ladder-98-above-4-2026-11-29"
headline: "Fed funds upper bound seen 4.0-4.25%: Kalshi ladder 98% above 4.0%"
semantic_title: "Fed funds ceiling stays near 4 to 4.25 percent after Dec meeting"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-11-29T17:16:38.000Z"
event_id: "CM-EVT-MR57HVWJT3"
event_slug: "kxfed-26dec"
event_question: "Federal funds upper bound following December 2026 meeting"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-26DEC-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Dec 9, 2026 meeting?"
  current_price: 0.07
  volume_24h_usd: 3859.35
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2026-12-16T19:05:00Z"
bullets:
  - "Kalshi ladder puts 98% odds above 4.0% but only 7% above 4.25%, pinning the implied ceiling at 4.0-4.25%."
  - "Warsh-era Fed signaling broadening inflation is fully consistent with the ladder's pricing of a hike stopping at 4.25%."
  - "The Kalshi ladder at CM-EVT-KWX3HB7XG9 shows 56% odds still above 4.25% on a longer horizon, suggesting some residual doubt about further tightening beyond December."
  - "Resolves via the Federal Reserve's official post-meeting rate announcement; watch for the December statement language on the pace of future hikes."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Fed Chair Kevin Warsh entered a pre-meeting quiet period with policymakers signaling broadening inflation, reinforcing rate-hike bets heading into the December FOMC."
    publisher: "Kyle Fitzgerald"
    published_at: "2026-11-29T17:16:38.000Z"
    source_url: "https://www.thenationalnews.com/business/economy/2026/11/29/us-fed-enters-quiet-period-as-policymakers-see-inflation-broadening/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Kyle Fitzgerald"
        source_url: "https://www.thenationalnews.com/business/economy/2026/11/29/us-fed-enters-quiet-period-as-policymakers-see-inflation-broadening/"
        retrieved_at: "2026-12-02T07:47:52+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder pricing is consistent with one more hike to 4.25% as the base case, with minimal probability of an overshoot."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Kyle Fitzgerald: US Fed enters quiet period as policymakers see inflation broadening |"
    url: "https://www.thenationalnews.com/business/economy/2026/11/29/us-fed-enters-quiet-period-as-policymakers-see-inflation-broadening/"
    published_at: "2026-11-29T17:16:38.000Z"
    retrieved_at: "2026-12-02T07:47:52+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
