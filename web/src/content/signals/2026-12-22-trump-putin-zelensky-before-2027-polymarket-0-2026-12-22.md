---
signal_id: "CMSIG2026122206"
signal_slug: "trump-putin-zelensky-before-2027-polymarket-0-2026-12-22"
headline: "Trump-Putin-Zelensky before 2027: Polymarket 0%"
semantic_title: "Trump-Putin-Zelensky three-way meeting before 2027 near zero"
telemetry: "Polymarket 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "lagging"
published_at: "2026-12-22T03:35:45.000Z"
event_id: "CM-EVT-QP1YL1BSS0"
event_slug: "trump-putin-and-zelensky-seen-together-before-2027"
event_question: "Will Trump, Putin, and Zelensky be seen together before 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xa04dcb7b7f5a313d09e7728ca39835be4096da877ca5fbae5e3a36af239433c3"
  question_raw: "Trump, Putin, and Zelensky seen together before 2027?"
  current_price: 0.004
  volume_24h_usd: 83.27
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices the three-way Trump-Putin-Zelensky summit contract at 0%, with volume up over 21,000% day over day."
  - "The year-end geopolitical review confirms no such summit materialized despite active Trump-Xi-Putin bilateral diplomacy throughout 2026."
  - "High volume on a 0%-priced contract with nine days left in 2026 is consistent with traders closing out positions on a near-certain NO resolution."
  - "Resolution via UMA oracle before January 1, 2027; physical co-presence of all three leaders required."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "A year-in-review piece recaps the US-Israel-Iran war, the Strait of Hormuz crisis, and Trump-Xi-Putin diplomatic engagements as the defining geopolitical events of 2026."
    publisher: "Aman Sahu"
    published_at: "2026-12-22T03:35:45.000Z"
    source_url: "https://www.business-standard.com/world-news/from-iran-war-to-trump-xi-putin-talks-how-geopolitics-shaped-2026-globally-126122200050_1.html"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Aman Sahu"
        source_url: "https://www.business-standard.com/world-news/from-iran-war-to-trump-xi-putin-talks-how-geopolitics-shaped-2026-globally-126122200050_1.html"
        retrieved_at: "2026-12-22T07:47:29+00:00"
  - type: "pm_response"
    notes: "Polymarket at 0% with record volume is consistent with year-end settlement flows, not new speculative positioning."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Aman Sahu: From Iran war to Trump-Xi-Putin talks: How geopolitics shaped 2026 glo"
    url: "https://www.business-standard.com/world-news/from-iran-war-to-trump-xi-putin-talks-how-geopolitics-shaped-2026-globally-126122200050_1.html"
    published_at: "2026-12-22T03:35:45.000Z"
    retrieved_at: "2026-12-22T07:47:29+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
