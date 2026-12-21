---
signal_id: "CMSIG2026121902"
signal_slug: "hegseth-out-by-dec-31-polymarket-3-2026-12-19"
headline: "Hegseth out by Dec 31: Polymarket 3%"
semantic_title: "Hegseth out by year-end stays a long shot"
telemetry: "Polymarket 3%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-19T12:37:24.000Z"
event_id: "CM-EVT-JWSH7Q94S8"
event_slug: "pete-hegseth-out-as-secretary-of-defense-by-december-31"
event_question: "Will Pete Hegseth be out as Secretary of Defense by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x0fcfcfc35d71424c0693c717d2e3bc9b8992910835d124d80cd2f01498f1d3dc"
  question_raw: "Pete Hegseth out as Secretary of Defense by December 31?"
  current_price: 0.033
  volume_24h_usd: 30372.814137
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket contract on Defense Secretary Pete Hegseth's exit by December 31 sits at 3%, resolving via UMA oracle."
  - "With only 10 days left in the year and no reported Hegseth-specific crisis, the market is consistent with low near-term exit odds."
  - "Lutnick's parallel contract at 4% shows similar pricing across Cabinet removal risk, suggesting the market treats week-end hearings as non-firing events."
  - "Both contracts expire December 31; the tight deadline compresses any residual probability further."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "NPR's week-in-politics recap highlighted Congress overriding Trump's Epstein veto and Commerce Secretary Howard Lutnick's difficult Nvidia hearing, with broader Cabinet turbulence in focus."
    publisher: "Alina Selyukh"
    published_at: "2026-12-19T12:37:24.000Z"
    source_url: "https://www.npr.org/2026/12/19/nx-s1-6081057/week-in-politics-congress-overrides-trump-epstein-veto-lutnick-grilled-on-nvidia"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Alina Selyukh"
        source_url: "https://www.npr.org/2026/12/19/nx-s1-6081057/week-in-politics-congress-overrides-trump-epstein-veto-lutnick-grilled-on-nvidia"
        retrieved_at: "2026-12-21T07:47:21+00:00"
  - type: "pm_response"
    notes: "Polymarket resolves via UMA oracle; 10-day window to resolution makes the 3% read credible given no reported dismissal signals."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Alina Selyukh: Week in Politics: Congress overrides Trump Epstein veto; Lutnick grill"
    url: "https://www.npr.org/2026/12/19/nx-s1-6081057/week-in-politics-congress-overrides-trump-epstein-veto-lutnick-grilled-on-nvidia"
    published_at: "2026-12-19T12:37:24.000Z"
    retrieved_at: "2026-12-21T07:47:21+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
