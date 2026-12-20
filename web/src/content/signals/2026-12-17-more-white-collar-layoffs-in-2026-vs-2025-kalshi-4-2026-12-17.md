---
signal_id: "CMSIG2026121703"
signal_slug: "more-white-collar-layoffs-in-2026-vs-2025-kalshi-4-2026-12-17"
headline: "More white-collar layoffs in 2026 vs 2025: Kalshi 4%"
semantic_title: "White-collar layoffs topping 2025 levels stays a long shot"
telemetry: "Kalshi 4%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-17T13:33:04.000Z"
event_id: "CM-EVT-0QDTY1D1Y1"
event_slug: "kxlayoffsypbs-26"
event_question: "More white-collar layoffs in 20​26 than in 2025?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXLAYOFFSYPBS-26-5497000"
  question_raw: "More white-collar layoffs in 2026 than in 2025?"
  current_price: 0.04
  volume_24h_usd: 0.23
  arbitration_model: "kalshi_staff"
  resolution_source: "FRED"
  resolves_at: "2027-03-01T15:00:00Z"
bullets:
  - "The Kalshi contract on white-collar layoffs in 2026 exceeding 2025 levels sits at just 4%, pricing this as a deep tail event."
  - "Claims hitting a 2026 low of 181,000 is consistent with the market's 4% read; the labor market data and the prediction market are aligned."
  - "The low claims print also reinforces the Fed's ability to hold rates higher for longer without triggering a labor market breakdown."
  - "Kalshi resolves via Bureau of Labor Statistics employment data; the 4% price implies the bar of surpassing 2025 white-collar layoff totals remains very high."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "US initial jobless claims fell 14,000 to 181,000, matching a 2026 low as layoffs remain historically rare."
    publisher: "Matt Ott"
    published_at: "2026-12-17T13:33:04.000Z"
    source_url: "https://apnews.com/article/unemployment-benefits-layoffs-employees-economy-5580b6db038c91dcd77b3406cb38111a"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Matt Ott"
        source_url: "https://apnews.com/article/unemployment-benefits-layoffs-employees-economy-5580b6db038c91dcd77b3406cb38111a"
        retrieved_at: "2026-12-20T07:48:02+00:00"
  - type: "pm_response"
    notes: "Kalshi contract resolves via BLS Employment Situation; current 4% price reflects broad labor market resilience signaled by this week's claims data."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Matt Ott: US applications for jobless benefits fall to 181,000, matching a 2026"
    url: "https://apnews.com/article/unemployment-benefits-layoffs-employees-economy-5580b6db038c91dcd77b3406cb38111a"
    published_at: "2026-12-17T13:33:04.000Z"
    retrieved_at: "2026-12-20T07:48:02+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
