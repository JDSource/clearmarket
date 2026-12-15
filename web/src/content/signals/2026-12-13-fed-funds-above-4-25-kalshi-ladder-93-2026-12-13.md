---
signal_id: "CMSIG2026121302"
signal_slug: "fed-funds-above-4-25-kalshi-ladder-93-2026-12-13"
headline: "Fed funds above 4.25%: Kalshi ladder 93%+"
semantic_title: "Fed funds above 4.25 percent stays heavily favored"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-13T14:00:53.000Z"
event_id: "CM-EVT-KWX3HB7XG9"
event_slug: "kxfed-27apr"
event_question: "Federal funds upper bound post-hike"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-27APR-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Apr 28, 2027 meeting?"
  current_price: 0.93
  volume_24h_usd: 346.51
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2027-05-05T18:05:00Z"
bullets:
  - "The Kalshi prediction market ladder prices 93% odds the federal funds upper bound finishes above 4.25%, with 97% above 4.00%."
  - "Warsh's hawkish framing and the confirmed 25bp hike to 4.00-4.25% are fully aligned with the ladder's distribution."
  - "The distribution shows near-unanimous pricing above 4.00% but only 93% above 4.25%, implying a slim tail on a reversal to exactly the new floor."
  - "Resolves via the Federal Reserve's official funds rate target; any unexpected emergency cut before year-end would shift the ladder sharply."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Fed Chair Kevin Warsh defended the December rate hike as necessary to protect consumer purchasing power amid persistent inflation."
    publisher: "Eric Revell"
    published_at: "2026-12-13T14:00:53.000Z"
    source_url: "https://www.foxbusiness.com/economy/fed-chair-kevin-warsh-says-rate-hike-aims-protect-americans-buying-power"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Eric Revell"
        source_url: "https://www.foxbusiness.com/economy/fed-chair-kevin-warsh-says-rate-hike-aims-protect-americans-buying-power"
        retrieved_at: "2026-12-15T07:47:29+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder implies the market treats the 4.00-4.25% range as a near-certain floor through the resolution date."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Eric Revell: Fed chair says inflation erodes consumers’ 'sense of well-being' as ce"
    url: "https://www.foxbusiness.com/economy/fed-chair-kevin-warsh-says-rate-hike-aims-protect-americans-buying-power"
    published_at: "2026-12-13T14:00:53.000Z"
    retrieved_at: "2026-12-15T07:47:29+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
