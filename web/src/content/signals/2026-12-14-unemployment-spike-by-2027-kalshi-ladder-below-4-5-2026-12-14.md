---
signal_id: "CMSIG2026121403"
signal_slug: "unemployment-spike-by-2027-kalshi-ladder-below-4-5-2026-12-14"
headline: "Unemployment spike by 2027: Kalshi ladder below 4.5%"
semantic_title: "Unemployment spike before 2027 stays near long-shot odds"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-14T22:04:16.000Z"
event_id: "CM-EVT-RBY62SKLC0"
event_slug: "kxu3max-27"
event_question: "Max U.S. unemployment before 2027"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXU3MAX-27-4.5"
  question_raw: "How high will unemployment get before 2027?"
  current_price: 0.03
  volume_24h_usd: 0.39
  arbitration_model: "kalshi_staff"
  resolution_source: "Bureau of Labor Statistics"
  resolves_at: "2027-03-09T15:00:00Z"
bullets:
  - "The Kalshi prediction market ladder prices only 3% on unemployment reaching 4.5% and 1% or less on any higher threshold before 2027."
  - "Mixed jobs and inflation data drew a 240x day-over-day surge in trading volume on this contract, signaling fresh market attention."
  - "With the Fed hiking and projecting more increases, recession risk is a live debate, yet the ladder still assigns negligible odds to serious unemployment spikes."
  - "Resolves via the Bureau of Labor Statistics Employment Situation report; the ladder would shift sharply on any unexpected large payroll contraction."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Fed is receiving conflicting signals with cooler-than-expected inflation but continued labor market strength and economic growth."
    publisher: "bankofoklahoma.com"
    published_at: "2026-12-14T22:04:16.000Z"
    source_url: "https://www.bankofoklahoma.com/insights/articles/by-the-numbers_081426"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "bankofoklahoma.com"
        source_url: "https://www.bankofoklahoma.com/insights/articles/by-the-numbers_081426"
        retrieved_at: "2026-12-15T07:47:29+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder's near-zero pricing across all unemployment thresholds above 4.5% stands in contrast to heightened public concern, with volume up 240x highlighting active positioning."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "bankofoklahoma.com: By the Numbers: Fed receiving conflicting inflation and job market sig"
    url: "https://www.bankofoklahoma.com/insights/articles/by-the-numbers_081426"
    published_at: "2026-12-14T22:04:16.000Z"
    retrieved_at: "2026-12-15T07:47:29+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
