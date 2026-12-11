---
signal_id: "CMSIG2026120901"
signal_slug: "fed-funds-upper-bound-seen-above-4-25-kalshi-85-2026-12-09"
headline: "Fed funds upper bound seen above 4.25%: Kalshi 85%"
semantic_title: "Fed funds upper bound prices in above 4.25 percent"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-09T13:02:02.000Z"
event_id: "CM-EVT-KWX3HB7XG9"
event_slug: "kxfed-27apr"
event_question: "Fed funds upper bound (post-Dec 2026 meeting)"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXFED-27APR-T4.25"
  question_raw: "Will the upper bound of the federal funds rate be above 4.25% following the Fed's Apr 28, 2027 meeting?"
  current_price: 0.85
  volume_24h_usd: 121.56
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve Board of Governors"
  resolves_at: "2027-05-05T18:05:00Z"
bullets:
  - "Kalshi ladder puts 85% odds the fed funds upper bound clears 4.25%, consistent with the Dec. 9 hike landing the range at 4.00%-4.25%."
  - "News of a confirmed 25 bps hike and further-hike signals aligns with the ladder pricing; the 4.25% strike at 85% reflects the market now pricing the next leg higher."
  - "The cut contract (Kalshi, 0%) rules out any reversal this year, squeezing the story firmly into one direction: tighter for longer."
  - "A companion Kalshi ladder (CM-EVT-5P6C5JFKT9) prices the 4.25% strike at only 71%, a 14-point gap versus this contract, suggesting some timeline uncertainty on when the upper bound breaches that level."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "The Federal Reserve raised its benchmark rate 25 basis points to 4.00%-4.25% on Dec. 9 and signaled two more hikes in 2027."
    publisher: "Stephen Alpher, James Van Straten"
    published_at: "2026-12-09T13:02:02.000Z"
    source_url: "https://www.coindesk.com/tech/2026/12/09/live-updates-bitcoin-challenges-usd50-000-ahead-of-fed-rate-hike"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Stephen Alpher, James Van Straten"
        source_url: "https://www.coindesk.com/tech/2026/12/09/live-updates-bitcoin-challenges-usd50-000-ahead-of-fed-rate-hike"
        retrieved_at: "2026-12-11T07:47:32+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder data provided; no intraday price move claimed, only the current distribution across strikes."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Stephen Alpher, James Van Straten: Live updates: Bitcoin slips below $50,000 after Fed hikes, points to f"
    url: "https://www.coindesk.com/tech/2026/12/09/live-updates-bitcoin-challenges-usd50-000-ahead-of-fed-rate-hike"
    published_at: "2026-12-09T13:02:02.000Z"
    retrieved_at: "2026-12-11T07:47:32+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
