---
signal_id: "CMSIG2026120703"
signal_slug: "fed-cut-greater-than-25bp-in-2026-kalshi-1-2026-12-07"
headline: "Fed cut greater than 25bp in 2026: Kalshi 1%"
semantic_title: "A Fed rate cut greater than 25bp this year stays a long shot"
telemetry: "Kalshi 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-07T11:01:00.000Z"
event_id: "CM-EVT-RWRZ1R3SD6"
event_slug: "kxlargecut-26"
event_question: "Will the Federal Reserve do a rate cut greater than 25 basis points this year?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXLARGECUT-26"
  question_raw: "Will the Fed cut rates more than 25 bps in 2026?"
  current_price: 0.009
  volume_24h_usd: 56.96
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "The Kalshi contract puts just 1% probability on the Fed cutting by more than 25 basis points in 2026, resolved via Federal Reserve decision."
  - "Despite a surprise November payrolls drop of 6,000, markets are not pricing any pivot; the jobs miss is being read as a tightening-labor-market anomaly, not a recession signal."
  - "The dollar bull trade faces near-term pressure from the jobs miss, but prediction markets show no expectation the Fed changes course toward cuts this year."
  - "Resolves via Federal Reserve 2026 decisions; the 1% price implies this outcome is effectively ruled out regardless of further labor data surprises."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "A surprise November jobs decline with nonfarm payrolls dropping 6,000 tested dollar positioning, but analysts say the soft print will not stop the Fed from hiking this week."
    publisher: "Hugh Leask"
    published_at: "2026-12-07T11:01:00.000Z"
    source_url: "https://www.cnbc.com/2026/12/07/dollar-rally-fed-jobs-report.html"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Hugh Leask"
        source_url: "https://www.cnbc.com/2026/12/07/dollar-rally-fed-jobs-report.html"
        retrieved_at: "2026-12-08T07:47:53+00:00"
  - type: "pm_response"
    notes: "Kalshi contract at 1%, resolving via Federal Reserve; consistent with unanimous analyst consensus that hikes, not cuts, remain the operative risk."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Hugh Leask: U.S. dollar rally faces Fed test after surprise November jobs decline"
    url: "https://www.cnbc.com/2026/12/07/dollar-rally-fed-jobs-report.html"
    published_at: "2026-12-07T11:01:00.000Z"
    retrieved_at: "2026-12-08T07:47:53+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
