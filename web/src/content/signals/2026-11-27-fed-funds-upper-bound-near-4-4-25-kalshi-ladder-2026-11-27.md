---
signal_id: "CMSIG2026112701"
signal_slug: "fed-funds-upper-bound-near-4-4-25-kalshi-ladder-2026-11-27"
headline: "Fed funds upper bound near 4-4.25%: Kalshi ladder"
semantic_title: "Fed funds upper bound seen near 4 to 4.25 percent"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-11-27T21:32:35.000Z"
event_id: "CM-EVT-MR57HVWJT3"
event_slug: "kxfed-26dec"
event_question: "Federal funds upper bound (ladder)"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-26DEC-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Dec 9, 2026 meeting?"
  current_price: 0.03
  volume_24h_usd: 92.01
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2026-12-16T19:05:00Z"
bullets:
  - "Kalshi ladder puts 96% odds on the upper bound clearing 4.0%, but collapses to only 3% above 4.25%, pinning the implied level in the 4.0-4.25% range."
  - "News reports a 99.2% CME FedWatch probability of a December 9 hike; the Kalshi distribution is fully consistent with that read, with volume up 152.9x day over day."
  - "The sharp cliff from 96% to 3% at the 4.25% strike signals the market treats December as done but prices little chance of a back-to-back move above that level."
  - "The Kalshi contract resolves via Federal Reserve announcement; any surprise hold or larger hike would force a dramatic redistribution at the 4.25% strike."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Markets price a near-certain December Fed rate hike to 4.0-4.25%, with January seen as the open question, per CME FedWatch and bond trader positioning."
    publisher: "Steven Tecson"
    published_at: "2026-11-27T21:32:35.000Z"
    source_url: "https://www.investing.com/analysis/feds-december-rate-hike-is-priced-in-but-january-remains-uncertain-200692473"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Steven Tecson"
        source_url: "https://www.investing.com/analysis/feds-december-rate-hike-is-priced-in-but-january-remains-uncertain-200692473"
        retrieved_at: "2026-11-30T07:47:58+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder data with a 152.9x volume surge confirms the December hike is the consensus trade heading into the Fed quiet period."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Steven Tecson: Fed’s December Rate Hike Is Priced In, but January Remains Uncertain |"
    url: "https://www.investing.com/analysis/feds-december-rate-hike-is-priced-in-but-january-remains-uncertain-200692473"
    published_at: "2026-11-27T21:32:35.000Z"
    retrieved_at: "2026-11-30T07:47:58+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
