---
signal_id: "CMSIG2026122005"
signal_slug: "hormuz-traffic-normal-by-dec-31-polymarket-0-2026-12-20"
headline: "Hormuz traffic normal by Dec 31: Polymarket 0%"
semantic_title: "Hormuz traffic returning to normal by year-end priced out"
telemetry: "Polymarket 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-20T00:00:26.000Z"
event_id: "CM-EVT-LCPV825X09"
event_slug: "strait-of-hormuz-traffic-returns-to-normal-by-december-31"
event_question: "Will Strait of Hormuz traffic return to normal by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5c79dfde05559b79a9cb9f7c4187e4d49632dd042572ae676952f812732591cc"
  question_raw: "Strait of Hormuz traffic returns to normal by December 31?"
  current_price: 0.003
  volume_24h_usd: 34439.082332
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract on Strait of Hormuz traffic returning to normal by December 31 sits at 0%, fully ruling out a near-term resolution."
  - "Rubio's statement that there is no progress toward ending the conflict is fully consistent with the 0% Polymarket read, the market and the official line are aligned."
  - "Flows running at 80% of normal implies a persistent supply disruption premium in energy markets through year-end."
  - "Polymarket resolves via UMA oracle; with 11 days to December 31 and no diplomatic progress, the 0% price leaves essentially no resolution pathway priced in."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "US Secretary of State Rubio said the US-Iran conflict is no closer to ending, with Strait of Hormuz flows running at only 80% of normal."
    publisher: "Ahmad Elmouniery"
    published_at: "2026-12-20T00:00:26.000Z"
    source_url: "https://www.aljazeera.com/news/liveblog/2026/12/20/iran-war-live-tehran-warns-us-of-greater-risks-if-fighting-resumes"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Ahmad Elmouniery"
        source_url: "https://www.aljazeera.com/news/liveblog/2026/12/20/iran-war-live-tehran-warns-us-of-greater-risks-if-fighting-resumes"
        retrieved_at: "2026-12-20T07:48:02+00:00"
  - type: "pm_response"
    notes: "Polymarket contract resolves via UMA oracle by December 31; Rubio's comments reinforce the market's zero probability on near-term normalization."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Ahmad Elmouniery: Iran war live: Rubio says no closer to ending conflict, Hormuz flows a"
    url: "https://www.aljazeera.com/news/liveblog/2026/12/20/iran-war-live-tehran-warns-us-of-greater-risks-if-fighting-resumes"
    published_at: "2026-12-20T00:00:26.000Z"
    retrieved_at: "2026-12-20T07:48:02+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
