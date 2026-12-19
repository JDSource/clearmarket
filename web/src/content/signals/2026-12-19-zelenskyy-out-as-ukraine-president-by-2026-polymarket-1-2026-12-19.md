---
signal_id: "CMSIG2026121906"
signal_slug: "zelenskyy-out-as-ukraine-president-by-2026-polymarket-1-2026-12-19"
headline: "Zelenskyy out as Ukraine president by 2026: Polymarket 1%"
semantic_title: "Zelenskyy staying as Ukraine president stays near certain"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-19T02:06:57.000Z"
event_id: "CM-EVT-355Q75KD17"
event_slug: "zelenskyy-out-as-ukraine-president-before-2027"
event_question: "Will Zelenskyy be out as Ukraine president by the end of 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x51f624dbbf14f9edb575fef1be6f7a303751de70783fa144fce27b957452c803"
  question_raw: "Zelenskyy out as Ukraine president by end of 2026?"
  current_price: 0.007
  volume_24h_usd: 14691.224325
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices only 1% on Zelenskyy leaving as Ukraine president before year-end 2026, resolved via UMA oracle."
  - "Zaluzhnyi's resignation removes a prominent rival from a high-profile position, but the market treats it as no meaningful threat to Zelenskyy's hold on power."
  - "Zelenskyy's public optimism on ceasefire prospects aligns with a continued leadership posture, consistent with the near-zero departure probability."
  - "Companion contract CM-EVT-5WJSMVBVS7 prices 0% on Putin leaving power by year-end, suggesting both leaders are priced as stable into 2027."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Zelenskyy said upcoming truces with Russia offer a good chance for a longer ceasefire, while Ukraine's ambassador to the UK, Valerii Zaluzhnyi, resigned unexpectedly."
    publisher: "Guardian staff"
    published_at: "2026-12-19T02:06:57.000Z"
    source_url: "https://www.theguardian.com/world/2026/dec/19/ukraine-war-briefing-zelenskyy-says-upcoming-truces-with-russia-offer-good-chance-for-longer-ceasefire"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Guardian staff"
        source_url: "https://www.theguardian.com/world/2026/dec/19/ukraine-war-briefing-zelenskyy-says-upcoming-truces-with-russia-offer-good-chance-for-longer-ceasefire"
        retrieved_at: "2026-12-19T07:47:51+00:00"
  - type: "pm_response"
    notes: "Polymarket at 1% reflects no credible near-term leadership disruption on the Ukrainian side despite diplomatic turbulence."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Guardian staff: Ukraine war briefing: Zelenskyy says upcoming truces with Russia offer"
    url: "https://www.theguardian.com/world/2026/dec/19/ukraine-war-briefing-zelenskyy-says-upcoming-truces-with-russia-offer-good-chance-for-longer-ceasefire"
    published_at: "2026-12-19T02:06:57.000Z"
    retrieved_at: "2026-12-19T07:47:51+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
