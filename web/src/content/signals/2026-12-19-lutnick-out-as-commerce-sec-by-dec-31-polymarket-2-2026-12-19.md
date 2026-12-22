---
signal_id: "CMSIG2026121902"
signal_slug: "lutnick-out-as-commerce-sec-by-dec-31-polymarket-2-2026-12-19"
headline: "Lutnick out as Commerce Sec by Dec 31: Polymarket 2%"
semantic_title: "Lutnick out as Commerce Secretary by Dec 31 stays near zero"
telemetry: "Polymarket 2%"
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
  current_price: 0.015
  volume_24h_usd: 17668.428518
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices the Lutnick departure contract at 2%, implying a 98% chance he remains Commerce Secretary through December 31."
  - "Despite the contentious Nvidia hearing, the Polymarket contract barely registers a threat to Lutnick's tenure, treating the political pressure as noise rather than a firing catalyst."
  - "A companion Polymarket contract on Pete Hegseth leaving as Defense Secretary by December 31 also sits at 3%, suggesting markets broadly discount imminent cabinet turnover."
  - "Resolution via UMA oracle by December 31, 2026; only a confirmed departure announcement before year-end settles this YES."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Commerce Secretary Howard Lutnick faced a rough congressional hearing over Nvidia export policy, with Congress also overriding Trump's Epstein Files veto in the same week."
    publisher: "Alina Selyukh"
    published_at: "2026-12-19T12:37:24.000Z"
    source_url: "https://www.npr.org/2026/12/19/nx-s1-6081057/week-in-politics-congress-overrides-trump-epstein-veto-lutnick-grilled-on-nvidia"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Alina Selyukh"
        source_url: "https://www.npr.org/2026/12/19/nx-s1-6081057/week-in-politics-congress-overrides-trump-epstein-veto-lutnick-grilled-on-nvidia"
        retrieved_at: "2026-12-22T07:47:29+00:00"
  - type: "pm_response"
    notes: "Polymarket at 2% is consistent with lame-duck political dynamics where cabinet dismissals are unlikely in the final days of a congressional term."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Alina Selyukh: Week in Politics: Congress overrides Trump Epstein veto; Lutnick grill"
    url: "https://www.npr.org/2026/12/19/nx-s1-6081057/week-in-politics-congress-overrides-trump-epstein-veto-lutnick-grilled-on-nvidia"
    published_at: "2026-12-19T12:37:24.000Z"
    retrieved_at: "2026-12-22T07:47:29+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
