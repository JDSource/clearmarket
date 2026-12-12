---
signal_id: "CMSIG2026121105"
signal_slug: "us-recognizes-pahlavi-as-iran-leader-polymarket-2-2026-12-11"
headline: "US recognizes Pahlavi as Iran leader: Polymarket 2%"
semantic_title: "US recognition of Reza Pahlavi as Iran leader stays a long shot"
telemetry: "Polymarket 2%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-11T18:52:51.000Z"
event_id: "CM-EVT-0SWQB28081"
event_slug: "us-recognizes-reza-pahlavi-as-leader-of-iran-in2026"
event_question: "Will the US recognize Reza Pahlavi as the leader of Iran by 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x0ac2141f45ac7ecb8477c64207db37f8f8efce800cbf705366771902e796e92a"
  question_raw: "US recognizes Reza Pahlavi as leader of Iran in 2026?"
  current_price: 0.023
  volume_24h_usd: 3161.149519
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices only 2% on the U.S. recognizing Reza Pahlavi as Iran's leader by 2026, via contract CM-EVT-0SWQB28081."
  - "Despite the blockade squeezing Iran's oil revenues to zero by month-end, Polymarket is not pricing a near-term regime-change recognition, coercive pressure and formal political recognition are distinct steps."
  - "The 2% price implies the market treats maximum economic pressure as more likely to produce negotiation than a U.S. legitimacy grant to an opposition leader before year-end."
  - "Resolution via UMA oracle; would require an explicit U.S. government declaration recognizing Pahlavi, a threshold well beyond the current blockade policy stance."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Iran is expected to run out of oil revenues by end of December due to the U.S. naval blockade, with senior Trump administration officials warning of potential escalation."
    publisher: "Spencer Kimball"
    published_at: "2026-12-11T18:52:51.000Z"
    source_url: "https://www.cnbc.com/2026/12/11/iran-oil-trump-blockade-strait-hormuz.html"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Spencer Kimball"
        source_url: "https://www.cnbc.com/2026/12/11/iran-oil-trump-blockade-strait-hormuz.html"
        retrieved_at: "2026-12-12T07:47:39+00:00"
  - type: "pm_response"
    notes: "Polymarket contract CM-EVT-0SWQB28081 at 2% treats Iran economic collapse and U.S. political recognition as sharply separated outcomes."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Spencer Kimball: U.S. naval blockade against Iran could trigger escalation as Tehran ru"
    url: "https://www.cnbc.com/2026/12/11/iran-oil-trump-blockade-strait-hormuz.html"
    published_at: "2026-12-11T18:52:51.000Z"
    retrieved_at: "2026-12-12T07:47:39+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
