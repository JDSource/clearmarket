---
signal_id: "CMSIG2026121704"
signal_slug: "lutnick-out-as-commerce-secretary-by-dec-31-polymarket-6-2026-12-17"
headline: "Lutnick out as Commerce Secretary by Dec 31: Polymarket 6%"
semantic_title: "Lutnick departure by December 31 stays a long shot at 6%"
telemetry: "Polymarket 6%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-17T07:06:00.000Z"
event_id: "CM-EVT-H31QLM4JT3"
event_slug: "howard-lutnick-out-as-secretary-of-commerce-by-december-31"
event_question: "Will Howard Lutnick be out as Secretary of Commerce by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x7978663d03b5c053dcea87b39e06fad5bcdd036b0c7febfa4309502c02f70c2c"
  question_raw: "Howard Lutnick out as Secretary of Commerce by December 31?"
  current_price: 0.06
  volume_24h_usd: 55437.411795
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket contract on Howard Lutnick leaving as Commerce Secretary by December 31 prices at 6%."
  - "Despite the combative hearing, the market holds Lutnick's departure at a long shot, consistent with Senate anger but not resignation-level pressure in a two-week window."
  - "Trading volume on the companion Epstein files event spiked 84,571% day over day, signaling that the Nvidia-Lutnick storyline is drawing fresh prediction-market attention."
  - "The 6% probability reflects a very short resolution window; Polymarket resolves via UMA oracle on whether Lutnick ceases to hold the Commerce Secretary role before January 1, 2027."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Commerce Secretary Howard Lutnick faced a combative Senate hearing over Nvidia AI chip sales to China while Congress overrode Trump's Epstein files veto."
    publisher: "Bridget Brown, Bernard McGhee, Luena Rodriguez-Feo Vileira, Carley Petesch"
    published_at: "2026-12-17T07:06:00.000Z"
    source_url: "https://apnews.com/live/trump-lutnick-nvidia-politics-updates-12-17-2026"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Bridget Brown, Bernard McGhee, Luena Rodriguez-Feo Vileira, Carley Petesch"
        source_url: "https://apnews.com/live/trump-lutnick-nvidia-politics-updates-12-17-2026"
        retrieved_at: "2026-12-18T07:47:30+00:00"
  - type: "pm_response"
    notes: "Polymarket resolves via UMA oracle; two-week window is the binding constraint keeping the contract at a long-shot 6% despite significant political pressure."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Bridget Brown, Bernard McGhee, Luena Rodriguez-Feo Vileira, Carley Petesch: Live updates: Trump vetoes Epstein files bill | AP News"
    url: "https://apnews.com/live/trump-lutnick-nvidia-politics-updates-12-17-2026"
    published_at: "2026-12-17T07:06:00.000Z"
    retrieved_at: "2026-12-18T07:47:30+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
