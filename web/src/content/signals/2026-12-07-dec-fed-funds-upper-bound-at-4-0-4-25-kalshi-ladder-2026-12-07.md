---
signal_id: "CMSIG2026120701"
signal_slug: "dec-fed-funds-upper-bound-at-4-0-4-25-kalshi-ladder-2026-12-07"
headline: "Dec Fed funds upper bound at 4.0-4.25%: Kalshi ladder"
semantic_title: "Fed funds upper bound seen near 4.0% after December"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-07T12:00:00.000Z"
event_id: "CM-EVT-MR57HVWJT3"
event_slug: "kxfed-26dec"
event_question: "December 2026 Fed funds upper bound"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-26DEC-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Dec 9, 2026 meeting?"
  current_price: 0.02
  volume_24h_usd: 1079.44
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2026-12-16T19:05:00Z"
bullets:
  - "Kalshi ladder pins the December 2026 Fed funds upper bound between 4.00% and 4.25%, with 98% probability above 4.00% but only 2% above 4.25%."
  - "Market pricing is consistent with the near-universal media consensus for a 25-basis-point hike Wednesday, with trading volume up 4,706% day over day signaling strong fresh attention."
  - "The sharp cutoff at 4.25% confirms markets see this as a 25bp move, not a 50bp surprise, echoing reporting that further hikes will be harder to justify."
  - "The Kalshi contract resolves via Federal Reserve decision; a surprise skip or a 50bp move would each create significant mispricing at current levels."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "The Fed is widely expected to raise rates Wednesday for the second time this year, though further hikes face a harder path as labor market signals soften."
    publisher: "Jennifer Schonberger"
    published_at: "2026-12-07T12:00:00.000Z"
    source_url: "https://finance.yahoo.com/economy/article/the-fed-is-set-to-raise-rates-this-week-its-next-move-is-less-clear-120000855.html"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Jennifer Schonberger"
        source_url: "https://finance.yahoo.com/economy/article/the-fed-is-set-to-raise-rates-this-week-its-next-move-is-less-clear-120000855.html"
        retrieved_at: "2026-12-08T07:47:53+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder, volume up 48x day over day, sharply concentrated between 4.00% and 4.25% upper bound."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Jennifer Schonberger: The Fed is set to raise rates this week. Its next move is less clear."
    url: "https://finance.yahoo.com/economy/article/the-fed-is-set-to-raise-rates-this-week-its-next-move-is-less-clear-120000855.html"
    published_at: "2026-12-07T12:00:00.000Z"
    retrieved_at: "2026-12-08T07:47:53+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
