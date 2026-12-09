---
signal_id: "CMSIG2026120607"
signal_slug: "zelenskyy-out-as-ukraine-president-by-2026-polymarket-1-2026-12-06"
headline: "Zelenskyy out as Ukraine president by 2026: Polymarket 1%"
semantic_title: "Zelenskyy staying as Ukraine president through year-end near certain"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-06T08:20:41.000Z"
event_id: "CM-EVT-355Q75KD17"
event_slug: "zelenskyy-out-as-ukraine-president-before-2027"
event_question: "Will Zelenskyy be out as Ukraine president by the end of 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x51f624dbbf14f9edb575fef1be6f7a303751de70783fa144fce27b957452c803"
  question_raw: "Zelenskyy out as Ukraine president by end of 2026?"
  current_price: 0.013
  volume_24h_usd: 5636.669021
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract on Zelenskyy leaving as Ukraine president by end of 2026 sits at 1%, pricing near-certain continuity."
  - "Despite Zelenskyy publicly accusing Trump of not wanting Ukraine to win, markets see no near-term leadership change risk."
  - "A companion Polymarket contract on Ukraine ceding territory to Russia by 2026 is also at 1%, suggesting markets see the war as frozen rather than resolving."
  - "The U.S. security guarantee contract for Ukraine sits at 3% on Polymarket, completing a consistent picture of diplomatic stalemate priced across all three linked contracts."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Politico reported Zelenskyy told Trump that Trump does not want Ukraine to win, as U.S. peace envoys met President Vladimir Putin in Moscow without a breakthrough."
    publisher: "Tim Ross, Daniella Cheslow, James Angelos, Kathryn Carlson, Paul McLeary"
    published_at: "2026-12-06T08:20:41.000Z"
    source_url: "https://www.politico.com/news/foreign-affairs"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Tim Ross, Daniella Cheslow, James Angelos, Kathryn Carlson, Paul McLeary"
        source_url: "https://www.politico.com/news/foreign-affairs"
        retrieved_at: "2026-12-09T07:47:39+00:00"
  - type: "pm_response"
    notes: "Polymarket prices across three linked Ukraine contracts all sit at 1-3%, reflecting market consensus that the conflict remains frozen through year-end."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Tim Ross, Daniella Cheslow, James Angelos, Kathryn Carlson, Paul McLeary: Foreign Affairs: Latest News, Top Stories & Analysis - POLITICO"
    url: "https://www.politico.com/news/foreign-affairs"
    published_at: "2026-12-06T08:20:41.000Z"
    retrieved_at: "2026-12-09T07:47:39+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
