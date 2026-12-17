---
signal_id: "CMSIG2026121605"
signal_slug: "trump-calls-for-thune-exit-kalshi-1-2026-12-16"
headline: "Trump calls for Thune exit: Kalshi 1%"
semantic_title: "Trump publicly calling for Thune to step down stays a long shot"
telemetry: "Kalshi 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-16T11:00:00.000Z"
event_id: "CM-EVT-57VMK4QRS7"
event_slug: "kxtrumpthuneout-27jan01"
event_question: "Will Trump publicly call for John Thune to step down as Senate Majority Leader?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXTRUMPTHUNEOUT-27JAN01"
  question_raw: "Will Donald Trump issue a statement about explicitly calling for John Thune to resign, step down, be replaced, or be removed from his position as Senate Majority Leader before Jan 1, 2027?"
  current_price: 0.01
  volume_24h_usd: 0.0
  arbitration_model: "kalshi_staff"
  resolution_source: "The Washington Post"
  resolves_at: "2027-01-08T15:00:00Z"
bullets:
  - "The Kalshi contract puts 1% odds on Trump publicly calling for Thune to step down as Senate Majority Leader."
  - "Despite Thune's visible struggles managing the Senate calendar, the market is not pricing meaningful executive pressure on the majority leader."
  - "The companion Kalshi contract CM-EVT-1WV8R9JXH3 sits at 99% on at least one reconciliation bill passing in 2026, suggesting the market expects the logjam to resolve without a leadership rupture."
  - "Resolves via The Washington Post as the named resolution source."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Senate Majority Leader John Thune faces a year-end legislative logjam as Republicans struggle to pass key bills before Democrats take control of Congress in January."
    publisher: "Helen Huiskes"
    published_at: "2026-12-16T11:00:00.000Z"
    source_url: "https://thehill.com/homenews/senate/6283501-senate-faces-tight-legislative-deadline/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Helen Huiskes"
        source_url: "https://thehill.com/homenews/senate/6283501-senate-faces-tight-legislative-deadline/"
        retrieved_at: "2026-12-17T07:47:39+00:00"
  - type: "pm_response"
    notes: "Kalshi contract at 1%; resolves via The Washington Post confirmation of a public Trump statement."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Helen Huiskes: Senate GOP struggles to pass key bills before Democrats take control"
    url: "https://thehill.com/homenews/senate/6283501-senate-faces-tight-legislative-deadline/"
    published_at: "2026-12-16T11:00:00.000Z"
    retrieved_at: "2026-12-17T07:47:39+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
