---
signal_id: "CMSIG2026122808"
signal_slug: "ukraine-cedes-territory-to-russia-by-2026-polymarket-0-2026-12-28"
headline: "Ukraine cedes territory to Russia by 2026: Polymarket 0%"
semantic_title: "Ukraine ceding territory to Russia by 2026 priced at zero"
telemetry: "Polymarket 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-28T06:00:09.000Z"
event_id: "CM-EVT-XP7FFT2MC9"
event_slug: "will-ukraine-agree-to-cede-territory-to-russia-before-2027"
event_question: "Will Ukraine agree to cede territory to Russia by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x21bf9a7dae81b6bd51acae73185686ab8997b81b1401e4be10e114d472599c26"
  question_raw: "Will Ukraine agree to cede territory to Russia before 2027?"
  current_price: 0.004
  volume_24h_usd: 3235.093049
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract on Ukraine agreeing to cede territory to Russia by 2026 sits at 0%, ruling out any territorial concession before year-end."
  - "Russia's refusal of a permanent ceasefire and Ukraine's parallel rejection of one-sided territorial deals are consistent with this zero pricing."
  - "Companion Polymarket contracts, US recognizing Russian sovereignty over Ukraine at 1%, US recognizing Russian sovereignty over Crimea at 0%, form a coherent zero-probability cluster."
  - "Resolution via UMA oracle requires a formal, recognized Ukrainian territorial concession; temporary truces carry no such implication."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Russia rejected a permanent ceasefire, saying Kyiv would use any pause to regroup, while both sides prepared for only a second temporary holiday truce."
    publisher: "Alex Croft"
    published_at: "2026-12-28T06:00:09.000Z"
    source_url: "https://www.independent.co.uk/news/world/europe/ukraine-russia-war-live-trump-putin-zelensky-ballistic-missile-truce-b3108967.html"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Alex Croft"
        source_url: "https://www.independent.co.uk/news/world/europe/ukraine-russia-war-live-trump-putin-zelensky-ballistic-missile-truce-b3108967.html"
        retrieved_at: "2026-12-28T07:47:31+00:00"
  - type: "pm_response"
    notes: "Polymarket resolves via UMA oracle; with only days left in 2026, the 0% price reflects near-certain non-resolution of any territorial agreement."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Alex Croft: Ukraine-Russia war latest: Moscow rejects permanent ceasefire saying K"
    url: "https://www.independent.co.uk/news/world/europe/ukraine-russia-war-live-trump-putin-zelensky-ballistic-missile-truce-b3108967.html"
    published_at: "2026-12-28T06:00:09.000Z"
    retrieved_at: "2026-12-28T07:47:31+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
