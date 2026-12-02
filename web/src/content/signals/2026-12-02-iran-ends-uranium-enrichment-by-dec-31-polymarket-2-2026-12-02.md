---
signal_id: "CMSIG2026120207"
signal_slug: "iran-ends-uranium-enrichment-by-dec-31-polymarket-2-2026-12-02"
headline: "Iran ends uranium enrichment by Dec 31: Polymarket 2%"
semantic_title: "Iran ending uranium enrichment by year-end stays near fully priced out"
telemetry: "Polymarket 2%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-02T02:00:34.000Z"
event_id: "CM-EVT-4CKJ2D3T77"
event_slug: "iran-agrees-to-end-enrichment-of-uranium-by-december-31"
event_question: "Will Iran agree to end enrichment of uranium by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xff68b32e6543ae8b44ccb520604b6ea224a1bac071a186fb65f6f40949a758df"
  question_raw: " Iran agrees to end enrichment of uranium by December 31?"
  current_price: 0.017
  volume_24h_usd: 132.632529
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket puts just 2% odds on Iran agreeing to end uranium enrichment by December 31, 2026."
  - "Iran's threat to close Gulf oil routes and Trump's statement he is not looking for a deal are both consistent with the near-zero market pricing of an enrichment agreement."
  - "The companion Polymarket contract on a US security guarantee for Ukraine (CM-EVT-VT4J8XSQN3) also sits at 3%, suggesting markets are broadly dismissing near-term resolution of multiple active geopolitical conflicts."
  - "Resolves via UMA oracle on whether Iran officially commits to halting uranium enrichment before year-end."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The UN Secretary-General called the US-Israel attack on Iran a miscalculation, as Iran's parliament speaker threatened to block Gulf oil exports unless the US lifts its blockade of Iranian ports."
    publisher: "Monitoring Desk"
    published_at: "2026-12-02T02:00:34.000Z"
    source_url: "https://www.dawn.com/news/2048460"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Monitoring Desk"
        source_url: "https://www.dawn.com/news/2048460"
        retrieved_at: "2026-12-02T07:47:52+00:00"
  - type: "pm_response"
    notes: "Polymarket's 2% price leaves essentially no probability of a diplomatic breakthrough on Iran nuclear talks before 2027."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Monitoring Desk: UN chief calls attack on Iran ‘miscalculation’ - World - DAWN.COM"
    url: "https://www.dawn.com/news/2048460"
    published_at: "2026-12-02T02:00:34.000Z"
    retrieved_at: "2026-12-02T07:47:52+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
