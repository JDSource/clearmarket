---
signal_id: "CMSIG2026112604"
signal_slug: "nov-2026-cpi-above-0-1-month-over-month-ladder-31-2026-11-26"
headline: "Nov 2026 CPI above -0.1% month-over-month: ladder 31%"
semantic_title: "CPI above negative 0.1 percent in November holds below 50%"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-11-26T18:20:06.000Z"
event_id: "CM-EVT-T57DHL6V48"
event_slug: "kxcpi-26nov"
event_question: "November 2026 CPI month-over-month change"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXCPI-26NOV-T-0.1"
  question_raw: "Will CPI rise more than -0.1% in November 2026?"
  current_price: 0.31
  volume_24h_usd: 615.56
  arbitration_model: "kalshi_staff"
  resolution_source: "Bureau of Labor Statistics"
  resolves_at: "2027-03-11T14:56:00Z"
bullets:
  - "The ladder puts only 31% on November CPI rising more than -0.1%, implying the market leans toward flat or negative monthly price change."
  - "Cleveland Fed nowcast for flat November prices aligns with the sub-50% probability at the -0.1% threshold; the market is consistent with the 'inflation peaked' narrative."
  - "The sharp drop in probabilities above 0.0% (5%) and higher strikes signals the market sees very little chance of a meaningfully positive monthly CPI print in November."
  - "Companion Kalshi contract on a Fed cut greater than 25bp this year sits at 1%, showing markets do not expect a soft November CPI to trigger policy reversal."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Cleveland Fed nowcast sees flat November consumer prices, suggesting October may have been the inflation peak at 3.8% PCE, while economists remain split on further Fed hikes."
    publisher: "Piero Cingari"
    published_at: "2026-11-26T18:20:06.000Z"
    source_url: "https://finabase.io/news/63662948"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Piero Cingari"
        source_url: "https://finabase.io/news/63662948"
        retrieved_at: "2026-11-29T07:47:42+00:00"
  - type: "pm_response"
    notes: "Ladder distribution read as market consensus on November monthly CPI; no intraday price move claimed."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Piero Cingari: Inflation May Have Peaked in October: Economists Split on How Many Fed"
    url: "https://finabase.io/news/63662948"
    published_at: "2026-11-26T18:20:06.000Z"
    retrieved_at: "2026-11-29T07:47:42+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
