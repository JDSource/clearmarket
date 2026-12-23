---
signal_id: "CMSIG2026122203"
signal_slug: "russia-ukraine-peace-deal-by-2026-polymarket-1-2026-12-22"
headline: "Russia-Ukraine peace deal by 2026: Polymarket 1%"
semantic_title: "Russia-Ukraine peace deal by 2026 stays near zero"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-22T00:00:00.000Z"
event_id: "CM-EVT-66S3LD3901"
event_slug: "russia-x-ukraine-peace-parlay"
event_question: "Will Russia and Ukraine reach a peace agreement by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x1fb51c9398ae0f164de29cfe3d53f291d4b953145c73a524135b35fb03fa6534"
  question_raw: "Russia x Ukraine Peace Parlay"
  current_price: 0.006
  volume_24h_usd: 4.22
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket contract on Russia and Ukraine reaching a peace agreement by 2026 sits at 1%."
  - "The economic development deal is a bilateral cooperation step, not a peace framework, leaving the market unmoved on a formal end to the war."
  - "A companion Polymarket contract on Ukraine ceding territory to Russia by 2026 also sits at 1%, showing no territorial resolution priced in either."
  - "Resolution: Polymarket UMA oracle settles on whether a formal Russia-Ukraine peace agreement is reached before the 2026 year-end cutoff."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The US and Ukraine agreed to a joint economic development deal, even as a US Senate bill to block tariffs failed and broader peace negotiations remain unresolved."
    publisher: "link.cfr.org"
    published_at: "2026-12-22T00:00:00.000Z"
    source_url: "https://link.cfr.org/public/39669809"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "link.cfr.org"
        source_url: "https://link.cfr.org/public/39669809"
        retrieved_at: "2026-12-23T07:47:24+00:00"
  - type: "pm_response"
    notes: "Polymarket prices peace at 1% despite the economic deal headline, treating the two tracks as entirely separate."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "link.cfr.org: Across the Globe"
    url: "https://link.cfr.org/public/39669809"
    published_at: "2026-12-22T00:00:00.000Z"
    retrieved_at: "2026-12-23T07:47:24+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
