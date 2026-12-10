---
signal_id: "CMSIG2026120805"
signal_slug: "harris-announces-2028-candidacy-kalshi-64-2026-12-08"
headline: "Harris announces 2028 candidacy: Kalshi 64%"
semantic_title: "Kamala Harris presidential announcement odds hold near 64%"
telemetry: "Kalshi 64%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-08T13:31:19.000Z"
event_id: "CM-EVT-P42DGX3XV8"
event_slug: "kxkamalarun-28"
event_question: "Will Kamala Harris announce her presidential candidacy?"
primary_market:
  platform: "kalshi"
  platform_market_id: "KXKAMALARUN-28-27JUL01"
  question_raw: "Will Kamala Harris announce a run for President of the United States before Jul 1, 2027?"
  current_price: 0.64
  volume_24h_usd: 473.04
  arbitration_model: "kalshi_staff"
  resolution_source: "ABC"
  resolves_at: "2027-07-01T00:00:00Z"
bullets:
  - "Kalshi prices 64% odds that Kamala Harris will announce a 2028 presidential candidacy, with trading volume up 49.9x day-over-day on this contract."
  - "AOC's move to the Senate removes a leading progressive rival from the 2028 field -- likely a catalyst for the volume surge on the Harris candidacy contract."
  - "The companion Polymarket contract (CM-EVT-Q16SDF41Z3) prices only 3% on Vance announcing he will not run in 2028, suggesting markets see active competition forming on both sides."
  - "Kalshi resolves this via ABC News reporting on a Harris announcement; the question hinges on a formal public statement, not polling or speculation."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "The Associated Press reported that Representative Alexandria Ocasio-Cortez's Senate run creates a void in the 2028 Democratic presidential race, with the story citing Nancy Pelosi's farewell address as the broader political backdrop."
    publisher: "The Associated Press"
    published_at: "2026-12-08T13:31:19.000Z"
    source_url: "https://apnews.com/article/president-donald-trump-congress-democrats-c8614fe35c78ba7f54b6bd28c1cd306c"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "The Associated Press"
        source_url: "https://apnews.com/article/president-donald-trump-congress-democrats-c8614fe35c78ba7f54b6bd28c1cd306c"
        retrieved_at: "2026-12-10T07:47:38+00:00"
  - type: "pm_response"
    notes: "Kalshi is the venue; the 49.9x volume spike is the strongest signal in this dataset outside the Fed rate ladder, flagging significant fresh positioning on the Harris 2028 question."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "The Associated Press: The Latest: AOC’s Senate run creates void in 2028 presidential race"
    url: "https://apnews.com/article/president-donald-trump-congress-democrats-c8614fe35c78ba7f54b6bd28c1cd306c"
    published_at: "2026-12-08T13:31:19.000Z"
    retrieved_at: "2026-12-10T07:47:38+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
