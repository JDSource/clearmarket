---
signal_id: "CMSIG2026120403"
signal_slug: "fed-cut-greater-than-25bps-in-2026-kalshi-1-2026-12-04"
headline: "Fed cut greater than 25bps in 2026: Kalshi 1%"
semantic_title: "Odds on a large Fed rate cut this year stay near zero"
telemetry: "Kalshi 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-04T16:07:09.000Z"
event_id: "CM-EVT-RWRZ1R3SD6"
event_slug: "kxlargecut-26"
event_question: "Will the Federal Reserve do a rate cut greater than 25 basis points this year?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXLARGECUT-26"
  question_raw: "Will the Fed cut rates more than 25 bps in 2026?"
  current_price: 0.013
  volume_24h_usd: 104.64
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "Kalshi prices just 1% on the Fed delivering a cut larger than 25 basis points at any point in 2026."
  - "Market is consistent with the news: mixed inflation and jobs data give the Fed no clear mandate for aggressive easing."
  - "The 1% reading means markets are not treating the -6,000 November payroll print as a catalyst for emergency rate relief."
  - "Kalshi resolves via Federal Reserve official action; the year-end deadline makes this effectively a final verdict on 2026 large-cut odds."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "The Fed faces conflicting signals, cooler-than-expected CPI and PPI but persistent above-target inflation and a shock November jobs loss, ahead of its December meeting."
    publisher: "bankofoklahoma.com"
    published_at: "2026-12-04T16:07:09.000Z"
    source_url: "https://www.bankofoklahoma.com/insights/articles/by-the-numbers_081426"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "bankofoklahoma.com"
        source_url: "https://www.bankofoklahoma.com/insights/articles/by-the-numbers_081426"
        retrieved_at: "2026-12-06T07:47:37+00:00"
  - type: "pm_response"
    notes: "Kalshi contract; 1% pricing signals deep consensus that the Fed will not deliver a jumbo cut regardless of soft labor data."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "bankofoklahoma.com: By the Numbers: Fed receiving conflicting inflation and job market sig"
    url: "https://www.bankofoklahoma.com/insights/articles/by-the-numbers_081426"
    published_at: "2026-12-04T16:07:09.000Z"
    retrieved_at: "2026-12-06T07:47:37+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
