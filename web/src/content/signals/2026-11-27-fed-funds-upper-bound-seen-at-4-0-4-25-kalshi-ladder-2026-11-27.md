---
signal_id: "CMSIG2026112701"
signal_slug: "fed-funds-upper-bound-seen-at-4-0-4-25-kalshi-ladder-2026-11-27"
headline: "Fed funds upper bound seen at 4.0-4.25%: Kalshi ladder"
semantic_title: "December Fed hike priced in, January still open"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-11-27T21:32:35.000Z"
event_id: "CM-EVT-MR57HVWJT3"
event_slug: "kxfed-26dec"
event_question: "Fed funds upper bound after December 2026 meeting"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-26DEC-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Dec 9, 2026 meeting?"
  current_price: 0.03
  volume_24h_usd: 69.29
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2026-12-16T19:05:00Z"
bullets:
  - "Kalshi ladder puts 95% on the upper bound above 4.0% but only 3% above 4.25%, implying the market sees December destination as 4.0-4.25%."
  - "News reports a 99.2% CME FedWatch probability for a December hike; the Kalshi distribution is broadly consistent, though the ladder implies the terminal level lands just below 4.25% upper bound."
  - "The sharp drop from 95% to 3% at the 4.25% strike signals the market treats December as the likely stopping point, not a step toward further tightening."
  - "The 1% probability at the 4.5% and higher strikes reflects the January uncertainty the article flags, markets are not pricing a follow-on hike."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "CME FedWatch showed a 99.2% chance of a quarter-point December hike as of Nov. 27, which would take the federal funds rate to 4.25-4.50%, while January remains uncertain."
    publisher: "Steven Tecson"
    published_at: "2026-11-27T21:32:35.000Z"
    source_url: "https://www.investing.com/analysis/feds-december-rate-hike-is-priced-in-but-january-remains-uncertain-200692473"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Steven Tecson"
        source_url: "https://www.investing.com/analysis/feds-december-rate-hike-is-priced-in-but-january-remains-uncertain-200692473"
        retrieved_at: "2026-11-29T07:47:42+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder data provided; no intraday price move claimed, distribution read as a snapshot of current rate-path consensus."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Steven Tecson: Fed’s December Rate Hike Is Priced In, but January Remains Uncertain |"
    url: "https://www.investing.com/analysis/feds-december-rate-hike-is-priced-in-but-january-remains-uncertain-200692473"
    published_at: "2026-11-27T21:32:35.000Z"
    retrieved_at: "2026-11-29T07:47:42+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
