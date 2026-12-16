---
signal_id: "CMSIG2026121502"
signal_slug: "fed-cut-greater-than-25-bps-in-2026-kalshi-0-2026-12-15"
headline: "Fed cut greater than 25 bps in 2026: Kalshi 0%"
semantic_title: "Fed rate cut above 25 bps this year priced out"
telemetry: "Kalshi 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-15T18:15:05.000Z"
event_id: "CM-EVT-RWRZ1R3SD6"
event_slug: "kxlargecut-26"
event_question: "Will the Federal Reserve do a rate cut greater than 25 basis points this year?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXLARGECUT-26"
  question_raw: "Will the Fed cut rates more than 25 bps in 2026?"
  current_price: 0.004
  volume_24h_usd: 19.72
  arbitration_model: "kalshi_staff"
  resolution_source: "Federal Reserve"
  resolves_at: "2027-01-01T15:00:00Z"
bullets:
  - "Kalshi prices zero probability on the Federal Reserve delivering a rate cut greater than 25 basis points in 2026."
  - "New York Fed President John Williams explicitly called for more rate hikes -- the Kalshi contract at 0% is fully aligned with that hawkish posture."
  - "With core producer prices running at 4.9% year-over-year, the market sees no near-term pivot toward aggressive easing."
  - "Resolution determined by the Federal Reserve's own rate decisions; the contract resolves no if any cut this year is 25 bps or smaller, or if rates rise."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "New York Fed President John Williams signaled more rate hikes are likely appropriate, citing persistent inflation and AI-driven supply shocks."
    publisher: "Jeff Cox"
    published_at: "2026-12-15T18:15:05.000Z"
    source_url: "https://www.cnbc.com/2026/12/15/rate-hikes-ai-new-york-fed-williams.html"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Jeff Cox"
        source_url: "https://www.cnbc.com/2026/12/15/rate-hikes-ai-new-york-fed-williams.html"
        retrieved_at: "2026-12-16T07:47:42+00:00"
  - type: "pm_response"
    notes: "Kalshi contract at 0% leaves no room for a large easing move in 2026, consistent with Williams's public guidance on further tightening."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Jeff Cox: New York Fed President Williams points to more rate hikes, cites AI's"
    url: "https://www.cnbc.com/2026/12/15/rate-hikes-ai-new-york-fed-williams.html"
    published_at: "2026-12-15T18:15:05.000Z"
    retrieved_at: "2026-12-16T07:47:42+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
