---
signal_id: "CMSIG2026122202"
signal_slug: "us-ukraine-security-guarantee-by-dec-31-polymarket-2-2026-12-22"
headline: "US Ukraine security guarantee by Dec 31: Polymarket 2%"
semantic_title: "US security guarantee for Ukraine stays a long shot"
telemetry: "Polymarket 2%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-22T15:38:56.000Z"
event_id: "CM-EVT-VT4J8XSQN3"
event_slug: "us-agrees-to-give-ukraine-security-guarantee-by-december-31"
event_question: "Will the U.S. agree to give Ukraine a security guarantee by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x26ed26fd53ec238c80afee64b55e098e4c8f7e0b64f332ff6713fd3b504ab350"
  question_raw: "U.S. agrees to give Ukraine security guarantee by December 31? "
  current_price: 0.021
  volume_24h_usd: 84.568
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket contract on the US agreeing to give Ukraine a security guarantee by December 31 sits at 2%."
  - "Kushner's public condition, that Kyiv cede territory first, is consistent with the market pricing near-zero odds on a guarantee this year."
  - "A companion Polymarket contract on Ukraine signing a peace deal before 2027 sits at 0%, suggesting markets see the entire negotiation framework as stalled."
  - "Resolution: Polymarket UMA oracle settles on whether a formal US security commitment to Ukraine is agreed before December 31, 2026."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Jared Kushner stated the US will not guarantee Ukraine's security unless Europe and Kyiv make territorial compromises with Russia."
    publisher: "Frank Andrews"
    published_at: "2026-12-22T15:38:56.000Z"
    source_url: "https://www.cbsnews.com/news/us-ukraine-russia-jared-kushner-europe-kyiv-security/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Frank Andrews"
        source_url: "https://www.cbsnews.com/news/us-ukraine-russia-jared-kushner-europe-kyiv-security/"
        retrieved_at: "2026-12-23T07:47:24+00:00"
  - type: "pm_response"
    notes: "Polymarket prices both the security guarantee and a peace deal near zero, fully aligned with Kushner's public hardline condition."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Frank Andrews: Jared Kushner says Europe and Kyiv must make security compromise with"
    url: "https://www.cbsnews.com/news/us-ukraine-russia-jared-kushner-europe-kyiv-security/"
    published_at: "2026-12-22T15:38:56.000Z"
    retrieved_at: "2026-12-23T07:47:24+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
