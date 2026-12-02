---
signal_id: "CMSIG2026120205"
signal_slug: "ukraine-cedes-territory-to-russia-by-2026-polymarket-5-volum-2026-12-02"
headline: "Ukraine cedes territory to Russia by 2026: Polymarket 5%, volume up 52x"
semantic_title: "Ukraine ceding territory to Russia stays a long shot by year-end"
telemetry: "Polymarket 5%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-02T00:05:30.000Z"
event_id: "CM-EVT-XP7FFT2MC9"
event_slug: "will-ukraine-agree-to-cede-territory-to-russia-before-2027"
event_question: "Will Ukraine agree to cede territory to Russia by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x21bf9a7dae81b6bd51acae73185686ab8997b81b1401e4be10e114d472599c26"
  question_raw: "Will Ukraine agree to cede territory to Russia before 2027?"
  current_price: 0.052
  volume_24h_usd: 532.41997
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket puts only 5% odds on Ukraine agreeing to cede territory to Russia by end of 2026, keeping the outcome a heavy long shot."
  - "Kushner's optimistic Senate briefing generated a 52x day-over-day volume surge on this contract, but the price held near its floor, showing the market is not convinced by the diplomatic tone."
  - "The companion Polymarket contract on a Ukraine-Russia peace deal (CM-EVT-DCQYWYX424) also sits at 3%, consistent with both outcomes being treated as remote by year-end."
  - "Resolves via UMA oracle; the contract requires Ukraine to formally agree to territorial concession, not merely enter talks."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Trump envoy Jared Kushner struck an upbeat tone after briefing senators on Russia-Ukraine negotiations, claiming Russia intends to find a way to end the war."
    publisher: "Seung Min Kim and Mary Clare Jalonick"
    published_at: "2026-12-02T00:05:30.000Z"
    source_url: "https://apnews.com/article/kushner-witkoff-russia-ukraine-war-talks-aa7684a961364bdc64522beede7dcbb6"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Seung Min Kim and Mary Clare Jalonick"
        source_url: "https://apnews.com/article/kushner-witkoff-russia-ukraine-war-talks-aa7684a961364bdc64522beede7dcbb6"
        retrieved_at: "2026-12-02T07:47:52+00:00"
  - type: "pm_response"
    notes: "Polymarket volume up 52x day-over-day confirms this is the highest-attention geopolitical contract of the session, yet odds held at 5%."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Seung Min Kim and Mary Clare Jalonick: Kushner strikes an upbeat tone on Russia-Ukraine talks after rare Sena"
    url: "https://apnews.com/article/kushner-witkoff-russia-ukraine-war-talks-aa7684a961364bdc64522beede7dcbb6"
    published_at: "2026-12-02T00:05:30.000Z"
    retrieved_at: "2026-12-02T07:47:52+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
