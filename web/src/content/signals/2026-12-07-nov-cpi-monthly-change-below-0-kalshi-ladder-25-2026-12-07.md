---
signal_id: "CMSIG2026120704"
signal_slug: "nov-cpi-monthly-change-below-0-kalshi-ladder-25-2026-12-07"
headline: "Nov CPI monthly change below 0%: Kalshi ladder 25%"
semantic_title: "November CPI staying flat or falling stays near 75% odds"
telemetry: "Kalshi ladder"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-07T20:12:34.000Z"
event_id: "CM-EVT-T57DHL6V48"
event_slug: "kxcpi-26nov"
event_question: "November 2026 CPI monthly change"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXCPI-26NOV-T-0.1"
  question_raw: "Will CPI rise more than -0.1% in November 2026?"
  current_price: 0.25
  volume_24h_usd: 1765.73
  arbitration_model: "kalshi_staff"
  resolution_source: "Bureau of Labor Statistics"
  resolves_at: "2027-03-11T14:56:00Z"
bullets:
  - "Kalshi ladder puts 25% odds on November CPI rising more than -0.1% month-over-month, implying 75% market probability of a flat or negative print."
  - "Consumer inflation expectations fell sharply in November per the survey, broadly consistent with the market's lean toward a soft or negative monthly CPI reading."
  - "The Fed's December 9 hike despite falling expectations suggests the Fed sees stickier underlying inflation than consumers do -- a cross-signal worth watching."
  - "Kalshi resolves this via the Bureau of Labor Statistics CPI release; the November report is the relevant data print."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "A consumer survey released December 7 showed one-year inflation expectations fell 0.4 percentage points to 3.5% in November, though consumers grew more worried about jobs and credit."
    publisher: "connectmoney.com"
    published_at: "2026-12-07T20:12:34.000Z"
    source_url: "https://www.connectmoney.com/evening-brief/consumers-see-inflation-easing-but-worry-more-about-jobs-credit-evening-brief-12-07-26/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "connectmoney.com"
        source_url: "https://www.connectmoney.com/evening-brief/consumers-see-inflation-easing-but-worry-more-about-jobs-credit-evening-brief-12-07-26/"
        retrieved_at: "2026-12-10T07:47:38+00:00"
  - type: "pm_response"
    notes: "Kalshi ladder is the venue; the distribution strongly skews toward a flat or negative November monthly CPI print."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "connectmoney.com: Consumers See Inflation Easing but Worry More About Jobs, Credit - Eve"
    url: "https://www.connectmoney.com/evening-brief/consumers-see-inflation-easing-but-worry-more-about-jobs-credit-evening-brief-12-07-26/"
    published_at: "2026-12-07T20:12:34.000Z"
    retrieved_at: "2026-12-10T07:47:38+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
