---
signal_id: "CMSIG2026120807"
signal_slug: "harris-announces-presidential-candidacy-kalshi-62-2026-12-08"
headline: "Harris announces presidential candidacy: Kalshi 62%"
semantic_title: "Kamala Harris presidential candidacy announcement builds to 62 percent"
telemetry: "Kalshi 62%"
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
  current_price: 0.62
  volume_24h_usd: 224.59
  arbitration_model: "kalshi_staff"
  resolution_source: "ABC"
  resolves_at: "2027-07-01T00:00:00Z"
bullets:
  - "Kalshi prices a 62% chance that Kamala Harris will announce a presidential candidacy, resolved via ABC News reporting."
  - "AOC's Senate pivot and Pelosi's exit reshape the 2028 Democratic field, and the Kalshi market reflects a majority view that Harris remains the most likely declared candidate."
  - "The companion Kalshi contract on which state votes first in the 2028 Democratic primary (CM-EVT-71JN7R5VC6) sits at 82%, pointing to an already-forming race structure."
  - "Resolution requires ABC News to report a formal candidacy announcement from Harris; no timeline is embedded in the contract question."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active kalshi market"
    story: "Representative Alexandria Ocasio-Cortez's Senate run was reported to create a void in the 2028 Democratic presidential race, with Representative Nancy Pelosi delivering a farewell address."
    publisher: "The Associated Press"
    published_at: "2026-12-08T13:31:19.000Z"
    source_url: "https://apnews.com/article/president-donald-trump-congress-democrats-c8614fe35c78ba7f54b6bd28c1cd306c"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "The Associated Press"
        source_url: "https://apnews.com/article/president-donald-trump-congress-democrats-c8614fe35c78ba7f54b6bd28c1cd306c"
        retrieved_at: "2026-12-11T07:47:32+00:00"
  - type: "pm_response"
    notes: "Kalshi contract resolves via ABC News; 62% majority odds reflect Harris as the leading prospective entrant in a reshuffling field."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "The Associated Press: The Latest: AOC’s Senate run creates void in 2028 presidential race"
    url: "https://apnews.com/article/president-donald-trump-congress-democrats-c8614fe35c78ba7f54b6bd28c1cd306c"
    published_at: "2026-12-08T13:31:19.000Z"
    retrieved_at: "2026-12-11T07:47:32+00:00"
field_provenance:
  pm_data: "kalshi_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
