---
signal_id: "CMSIG2026120106"
signal_slug: "us-security-guarantee-for-ukraine-by-dec-31-polymarket-3-2026-12-01"
headline: "US security guarantee for Ukraine by Dec 31: Polymarket 3%"
semantic_title: "US security guarantee for Ukraine stays near fully priced out"
telemetry: "Polymarket 3%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-01T14:16:57.000Z"
event_id: "CM-EVT-VT4J8XSQN3"
event_slug: "us-agrees-to-give-ukraine-security-guarantee-by-december-31"
event_question: "Will the U.S. agree to give Ukraine a security guarantee by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x26ed26fd53ec238c80afee64b55e098e4c8f7e0b64f332ff6713fd3b504ab350"
  question_raw: "U.S. agrees to give Ukraine security guarantee by December 31? "
  current_price: 0.034
  volume_24h_usd: 3663.367782
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket puts just 3% odds on the US formally agreeing to a security guarantee for Ukraine by December 31, 2026."
  - "The NATO-lite proposal and allied hesitation reported by Politico are consistent with the market's near-zero pricing of a formal guarantee this year."
  - "The Polymarket contract on Ukraine ceding territory (CM-EVT-XP7FFT2MC9) also sits at only 5%, so markets are pricing very little progress on either side of a settlement framework."
  - "Resolves via UMA oracle on whether a formal US security commitment to Ukraine is officially announced before year-end."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Politico reported the US wants a NATO-lite arrangement for Ukraine while allies expressed reservations, and Kushner claimed progress in negotiations without providing evidence."
    publisher: "Victor Jack, Daniella Cheslow, Alexander Burns, Cheyanne M. Daniels, Hannah Roberts"
    published_at: "2026-12-01T14:16:57.000Z"
    source_url: "https://www.politico.com/news/foreign-affairs"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Victor Jack, Daniella Cheslow, Alexander Burns, Cheyanne M. Daniels, Hannah Roberts"
        source_url: "https://www.politico.com/news/foreign-affairs"
        retrieved_at: "2026-12-02T07:47:52+00:00"
  - type: "pm_response"
    notes: "Polymarket's 3% pricing signals the market views any near-term US-Ukraine security deal as essentially off the table for 2026."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Victor Jack, Daniella Cheslow, Alexander Burns, Cheyanne M. Daniels, Hannah Roberts: Foreign Affairs: Latest News, Top Stories & Analysis - POLITICO"
    url: "https://www.politico.com/news/foreign-affairs"
    published_at: "2026-12-01T14:16:57.000Z"
    retrieved_at: "2026-12-02T07:47:52+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
