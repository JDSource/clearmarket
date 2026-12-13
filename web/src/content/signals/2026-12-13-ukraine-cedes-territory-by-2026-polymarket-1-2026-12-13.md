---
signal_id: "CMSIG2026121307"
signal_slug: "ukraine-cedes-territory-by-2026-polymarket-1-2026-12-13"
headline: "Ukraine cedes territory by 2026: Polymarket 1%"
semantic_title: "Ukraine ceding territory to Russia by 2026 stays a long shot"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-13T02:05:27.000Z"
event_id: "CM-EVT-XP7FFT2MC9"
event_slug: "will-ukraine-agree-to-cede-territory-to-russia-before-2027"
event_question: "Will Ukraine agree to cede territory to Russia by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x21bf9a7dae81b6bd51acae73185686ab8997b81b1401e4be10e114d472599c26"
  question_raw: "Will Ukraine agree to cede territory to Russia before 2027?"
  current_price: 0.011
  volume_24h_usd: 1000.00091
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract on Ukraine agreeing to cede territory to Russia by 2026 sits at 1%."
  - "Trump's public pressure on Zelenskyy to go to Moscow and accept a deal has not shifted the market; the 1% reading suggests traders see formal territorial concession before year-end as effectively ruled out."
  - "Zelenskyy's public pushback and the holiday ceasefire framing as a confidence-builder rather than a peace framework align with the market's skepticism."
  - "Volume on the companion Russia-Ukraine peace agreement by 2026 contract (CM-EVT-66S3LD3901) surged 21x day-over-day, flagging active reassessment even as the price holds at 1%."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Trump urged Zelenskyy to agree to a peace deal and travel to Moscow for talks on the eve of the G20 summit, as Putin confirmed he would join virtually."
    publisher: "Steve Holland"
    published_at: "2026-12-13T02:05:27.000Z"
    source_url: "https://www.japantimes.co.jp/news/2026/12/13/world/politics/trump-g20-zelenskyy-peace-deal/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Steve Holland"
        source_url: "https://www.japantimes.co.jp/news/2026/12/13/world/politics/trump-g20-zelenskyy-peace-deal/"
        retrieved_at: "2026-12-13T07:47:41+00:00"
  - type: "pm_response"
    notes: "Polymarket contract resolves via UMA oracle on a formal territorial cession agreement; the 18-day window to year-end makes resolution near-impossible absent a sudden breakthrough."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Steve Holland: Trump, on eve of G20 summit, urges Zelenskyy to agree to peace deal -"
    url: "https://www.japantimes.co.jp/news/2026/12/13/world/politics/trump-g20-zelenskyy-peace-deal/"
    published_at: "2026-12-13T02:05:27.000Z"
    retrieved_at: "2026-12-13T07:47:41+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
