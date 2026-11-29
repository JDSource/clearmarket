---
signal_id: "CMSIG2026112805"
signal_slug: "trump-endorses-vance-for-2028-before-2027-polymarket-1-2026-11-28"
headline: "Trump endorses Vance for 2028 before 2027: Polymarket 1%"
semantic_title: "Trump endorsing Vance for president before 2027 stays a long shot"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-11-28T17:00:15.000Z"
event_id: "CM-EVT-VYGG3P41R5"
event_slug: "will-trump-endorse-jd-vance-for-president-before-2027"
event_question: "Will Trump endorse JD Vance for president before 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x9c414cb64000dc7645b2bba8d7586746f3ddb1cfd1b564769188b81cd63ad667"
  question_raw: "Will Trump endorse JD Vance for president before 2027?"
  current_price: 0.012
  volume_24h_usd: 47.72
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket puts just 1% on Trump endorsing JD Vance for president before 2027."
  - "The post-midterm analysis highlights Vance's diminished standing, consistent with near-zero market odds of a formal Trump endorsement in the near term."
  - "No live-price companion contract on Vance's 2028 candidacy was provided; the 1% endorsement figure is the only actionable market read available."
  - "Resolution via Polymarket's UMA oracle; the contract requires a confirmed public Trump endorsement of Vance as a 2028 presidential candidate before January 1, 2027."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "JD Vance faces an uncomfortable political reality after the Democratic midterm wave, with his association with Trump's tariff agenda now a liability heading into 2028."
    publisher: "Zachary B. Wolf"
    published_at: "2026-11-28T17:00:15.000Z"
    source_url: "https://www.cnn.com/2026/11/28/politics/trump-maga-movement-successor-republicans"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Zachary B. Wolf"
        source_url: "https://www.cnn.com/2026/11/28/politics/trump-maga-movement-successor-republicans"
        retrieved_at: "2026-11-29T07:47:42+00:00"
  - type: "pm_response"
    notes: "Polymarket contract at 1%; consistent with the narrative of Vance's weakened political position after the 2026 midterm losses."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Zachary B. Wolf: JD Vance faces an uncomfortable new reality ahead of 2028"
    url: "https://www.cnn.com/2026/11/28/politics/trump-maga-movement-successor-republicans"
    published_at: "2026-11-28T17:00:15.000Z"
    retrieved_at: "2026-11-29T07:47:42+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
