---
signal_id: "CMSIG2026122306"
signal_slug: "trump-restricts-snap-benefits-by-2027-kalshi-0-2026-12-23"
headline: "Trump restricts SNAP benefits by 2027: Kalshi 0%"
semantic_title: "SNAP benefit restrictions by 2027 priced as near-certain no"
telemetry: "Kalshi 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "lagging"
published_at: "2026-12-23T22:00:15.000Z"
event_id: "CM-EVT-ZFR6MB25G2"
event_slug: "kxsnaprestrict-27"
event_question: "Will Trump restrict SNAP benefits by 2027?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXSNAPRESTRICT-27-JAN04"
  question_raw: "Will a bill that restricts SNAP benefits become law before Jan 4, 2027?"
  current_price: 0.004
  volume_24h_usd: 0.0
  arbitration_model: "kalshi_staff"
  resolution_source: "White House"
  resolves_at: "2027-01-04T15:00:00Z"
bullets:
  - "The Kalshi contract at 0% puts virtually no odds on Trump restricting SNAP benefits before 2027, resolving via the White House."
  - "The farm bill signing, which typically reauthorizes SNAP without major restrictions, is consistent with Kalshi's zero pricing on a SNAP cutback."
  - "A fresh five-year farm bill reauthorization makes mid-cycle SNAP restrictions procedurally difficult before the 2027 resolution deadline."
  - "Resolution is via White House confirmation of an enacted SNAP restriction; with the farm bill just signed locking in the program, the trigger path has narrowed further."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "President Trump signed a $1.4 trillion farm bill at Mar-a-Lago, a five-year reauthorization that covers agricultural and nutrition programs including SNAP."
    publisher: "The Hill Staff"
    published_at: "2026-12-23T22:00:15.000Z"
    source_url: "https://thehill.com/homenews/administration/6298710-live-updates-trump-farm-bill-dc-red-cross/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "The Hill Staff"
        source_url: "https://thehill.com/homenews/administration/6298710-live-updates-trump-farm-bill-dc-red-cross/"
        retrieved_at: "2026-12-25T07:47:51+00:00"
  - type: "pm_response"
    notes: "Kalshi at 0% on SNAP restrictions resolves via the White House; the newly signed farm bill is the most direct recent data point and aligns with zero pricing."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "The Hill Staff: Live updates: Donald Trump to sign farm bill; US, China extend trade d"
    url: "https://thehill.com/homenews/administration/6298710-live-updates-trump-farm-bill-dc-red-cross/"
    published_at: "2026-12-23T22:00:15.000Z"
    retrieved_at: "2026-12-25T07:47:51+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
