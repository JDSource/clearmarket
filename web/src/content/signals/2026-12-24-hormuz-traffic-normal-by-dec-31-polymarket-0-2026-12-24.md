---
signal_id: "CMSIG2026122404"
signal_slug: "hormuz-traffic-normal-by-dec-31-polymarket-0-2026-12-24"
headline: "Hormuz traffic normal by Dec 31: Polymarket 0%"
semantic_title: "Strait of Hormuz back to normal by year-end stays a long shot"
telemetry: "Polymarket 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-24T00:00:00.000Z"
event_id: "CM-EVT-LCPV825X09"
event_slug: "strait-of-hormuz-traffic-returns-to-normal-by-december-31"
event_question: "Will Strait of Hormuz traffic return to normal by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5c79dfde05559b79a9cb9f7c4187e4d49632dd042572ae676952f812732591cc"
  question_raw: "Strait of Hormuz traffic returns to normal by December 31?"
  current_price: 0.002
  volume_24h_usd: 30264.734911
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract on Strait of Hormuz traffic returning to normal by December 31 sits at 0%, per provided data."
  - "Active tanker strikes and Houthi drone attacks on Riyadh reported December 24 are fully consistent with Polymarket's near-zero pricing."
  - "With only seven days to resolution, the 0% read reflects the physical reality: four tankers ablaze and no ceasefire in the Gulf."
  - "A companion contract CM-EVT-78FY38Z4R5 (Hormuz normal by August 30) would show whether markets see any medium-term resolution path."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Houthi drones targeted Riyadh and four tankers were reported ablaze in the Strait of Hormuz amid ongoing Iran-linked conflict in the Gulf."
    publisher: "Ahmad Elmouniery, Mariem Bah"
    published_at: "2026-12-24T00:00:00.000Z"
    source_url: "https://www.aljazeera.com/news/liveblog/2026/12/24/iran-war-live-houthi-drones-target-riyadh-four-tankers-ablaze-in-hormuz"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Ahmad Elmouniery, Mariem Bah"
        source_url: "https://www.aljazeera.com/news/liveblog/2026/12/24/iran-war-live-houthi-drones-target-riyadh-four-tankers-ablaze-in-hormuz"
        retrieved_at: "2026-12-24T07:47:41+00:00"
  - type: "pm_response"
    notes: "Polymarket contract resolves via UMA oracle; settlement requires objective evidence of normalized commercial traffic through the strait by December 31."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Ahmad Elmouniery, Mariem Bah: Iran war live: Houthi drones target Riyadh; 4 tankers ablaze in Hormuz"
    url: "https://www.aljazeera.com/news/liveblog/2026/12/24/iran-war-live-houthi-drones-target-riyadh-four-tankers-ablaze-in-hormuz"
    published_at: "2026-12-24T00:00:00.000Z"
    retrieved_at: "2026-12-24T07:47:41+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
