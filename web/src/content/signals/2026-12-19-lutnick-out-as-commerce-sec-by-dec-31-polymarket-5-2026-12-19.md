---
signal_id: "CMSIG2026121906"
signal_slug: "lutnick-out-as-commerce-sec-by-dec-31-polymarket-5-2026-12-19"
headline: "Lutnick out as Commerce Sec by Dec 31: Polymarket 5%"
semantic_title: "Lutnick out as Commerce Secretary by Dec 31 stays a long shot"
telemetry: "Polymarket 5%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-19T12:37:24.000Z"
event_id: "CM-EVT-H31QLM4JT3"
event_slug: "howard-lutnick-out-as-secretary-of-commerce-by-december-31"
event_question: "Will Howard Lutnick be out as Secretary of Commerce by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x7978663d03b5c053dcea87b39e06fad5bcdd036b0c7febfa4309502c02f70c2c"
  question_raw: "Howard Lutnick out as Secretary of Commerce by December 31?"
  current_price: 0.049
  volume_24h_usd: 21766.26611
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract on Howard Lutnick being removed as Commerce Secretary by December 31 sits at 5%, keeping the outcome firmly in long-shot territory."
  - "Despite a bruising Senate hearing on Nvidia, the market is not treating the political pressure as a credible removal threat, the 5% price holds well below any majority."
  - "Congress overriding Trump's Epstein veto signals growing legislative independence, but the market is not extending that read to cabinet-level dismissal risk."
  - "A companion Polymarket contract on Pete Hegseth departing as Defense Secretary by December 31 is also at 5%, suggesting the market sees cabinet stability holding across departments through year-end."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Commerce Secretary Howard Lutnick faced a rough Senate hearing on Nvidia policy, drawing bipartisan scrutiny as Congress grows bolder challenging the Trump administration."
    publisher: "Alina Selyukh"
    published_at: "2026-12-19T12:37:24.000Z"
    source_url: "https://www.npr.org/2026/12/19/nx-s1-6081057/week-in-politics-congress-overrides-trump-epstein-veto-lutnick-grilled-on-nvidia"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Alina Selyukh"
        source_url: "https://www.npr.org/2026/12/19/nx-s1-6081057/week-in-politics-congress-overrides-trump-epstein-veto-lutnick-grilled-on-nvidia"
        retrieved_at: "2026-12-20T07:48:02+00:00"
  - type: "pm_response"
    notes: "Polymarket resolves via UMA oracle by December 31; both Lutnick and Hegseth contracts price near-identical 5% departure odds with 11 days remaining."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Alina Selyukh: Week in Politics: Congress overrides Trump Epstein veto; Lutnick grill"
    url: "https://www.npr.org/2026/12/19/nx-s1-6081057/week-in-politics-congress-overrides-trump-epstein-veto-lutnick-grilled-on-nvidia"
    published_at: "2026-12-19T12:37:24.000Z"
    retrieved_at: "2026-12-20T07:48:02+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
