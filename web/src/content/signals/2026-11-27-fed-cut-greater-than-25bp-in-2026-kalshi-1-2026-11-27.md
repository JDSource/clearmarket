---
signal_id: "CMSIG2026112702"
signal_slug: "fed-cut-greater-than-25bp-in-2026-kalshi-1-2026-11-27"
headline: "Fed cut greater than 25bp in 2026: Kalshi 1%"
semantic_title: "A rate cut above 25 basis points this year stays a long shot"
telemetry: "Kalshi 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-11-27T20:08:05.000Z"
event_id: "CM-EVT-RWRZ1R3SD6"
event_slug: "kxlargecut-26"
event_question: "Will the Federal Reserve do a rate cut greater than 25 basis points this year?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXLARGECUT-26"
  question_raw: "Will the Fed cut rates more than 25 bps in 2026?"
  current_price: 0.011
  volume_24h_usd: 40.53
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "Kalshi puts just 1% on the Federal Reserve cutting rates by more than 25 basis points in 2026."
  - "Mixed inflation data described in the story, cooler headline prints but slow progress toward 2%, aligns with the near-zero probability; markets see no case for an outsized cut."
  - "With Q3 GDP now revised to 4.3% and October PCE at 3.8%, the macro backdrop actively argues against any cut, consistent with a 1% Kalshi reading."
  - "Resolution source is the Federal Reserve itself; the contract would settle YES only if a single meeting produces a cut exceeding one standard quarter-point move."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Fed is receiving conflicting signals with cooler-than-expected CPI and PPI but persistent core inflation and strong growth, leaving rate-cut prospects dim."
    publisher: "bankofoklahoma.com"
    published_at: "2026-11-27T20:08:05.000Z"
    source_url: "https://www.bankofoklahoma.com/insights/articles/by-the-numbers_081426"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "bankofoklahoma.com"
        source_url: "https://www.bankofoklahoma.com/insights/articles/by-the-numbers_081426"
        retrieved_at: "2026-11-29T07:47:42+00:00"
  - type: "pm_response"
    notes: "Kalshi contract at 1%; price consistent with the tightening narrative dominant across multiple concurrent stories this week."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "bankofoklahoma.com: By the Numbers: Fed receiving conflicting inflation and job market sig"
    url: "https://www.bankofoklahoma.com/insights/articles/by-the-numbers_081426"
    published_at: "2026-11-27T20:08:05.000Z"
    retrieved_at: "2026-11-29T07:47:42+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
