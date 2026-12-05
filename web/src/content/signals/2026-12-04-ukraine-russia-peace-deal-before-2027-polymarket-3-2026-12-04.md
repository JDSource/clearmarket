---
signal_id: "CMSIG2026120404"
signal_slug: "ukraine-russia-peace-deal-before-2027-polymarket-3-2026-12-04"
headline: "Ukraine-Russia peace deal before 2027: Polymarket 3%"
semantic_title: "Ukraine peace deal by year-end stays a long shot"
telemetry: "Polymarket 3%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-04T04:40:26.000Z"
event_id: "CM-EVT-DCQYWYX424"
event_slug: "ukraine-signs-peace-deal-with-russia-before-2027"
event_question: "Will Ukraine sign a peace deal with Russia before 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x4167e22670f31e5f93d132f78108f3fae809bd15cadf78983eff096845ed1415"
  question_raw: "Ukraine signs peace deal with Russia before 2027?"
  current_price: 0.032
  volume_24h_usd: 4871.50041
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract CM-EVT-DCQYWYX424 prices a Ukraine-Russia peace deal before 2027 at just 3%."
  - "Rubio's public assessment that Moscow is not serious about negotiations is consistent with the 3% pricing, as diplomatic signals remained deeply negative this week."
  - "Companion Polymarket contract CM-EVT-66S3LD3901 prices a peace agreement by 2026 at 0%, while CM-EVT-XP7FFT2MC9 on Ukraine ceding territory sits at 1%, the full cluster points to near-zero resolution probability."
  - "Resolution requires a formal signed peace agreement before January 1, 2027, leaving fewer than four weeks; Russian aerial intensification makes that mechanically near-impossible."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Secretary of State Marco Rubio said Moscow is 'not serious' about a peace deal and warned the conflict could spread, as Russia continued aerial strikes killing at least eight in Ukraine."
    publisher: "Alex Croft"
    published_at: "2026-12-04T04:40:26.000Z"
    source_url: "https://www.independent.co.uk/news/world/europe/ukraine-russia-war-live-trump-putin-nato-peace-deal-map-b3096610.html"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Alex Croft"
        source_url: "https://www.independent.co.uk/news/world/europe/ukraine-russia-war-live-trump-putin-nato-peace-deal-map-b3096610.html"
        retrieved_at: "2026-12-05T07:47:46+00:00"
  - type: "pm_response"
    notes: "Polymarket contract CM-EVT-DCQYWYX424 resolves via UMA oracle; at 3%, it reflects near-universal market consensus against a 2026 peace deal."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Alex Croft: Russia-Ukraine war latest: Rubio says Moscow ‘not serious’ about peace"
    url: "https://www.independent.co.uk/news/world/europe/ukraine-russia-war-live-trump-putin-nato-peace-deal-map-b3096610.html"
    published_at: "2026-12-04T04:40:26.000Z"
    retrieved_at: "2026-12-05T07:47:46+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
