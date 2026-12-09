---
signal_id: "CMSIG2026120805"
signal_slug: "iran-ends-uranium-enrichment-by-dec-31-polymarket-1-2026-12-08"
headline: "Iran ends uranium enrichment by Dec 31: Polymarket 1%"
semantic_title: "Iran uranium enrichment deal by year-end remains a near-certainty no"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-08T13:15:11.000Z"
event_id: "CM-EVT-4CKJ2D3T77"
event_slug: "iran-agrees-to-end-enrichment-of-uranium-by-december-31"
event_question: "Will Iran agree to end enrichment of uranium by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xff68b32e6543ae8b44ccb520604b6ea224a1bac071a186fb65f6f40949a758df"
  question_raw: " Iran agrees to end enrichment of uranium by December 31?"
  current_price: 0.013
  volume_24h_usd: 84.2
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "The Polymarket contract on Iran agreeing to end uranium enrichment by December 31 is priced at 1%, essentially ruling out a deal."
  - "Araghchi's public framing of enrichment as the 'main problem' in talks aligns with the market's near-zero probability of resolution this year."
  - "A companion Polymarket contract on Congress approving an Iran deal by 2026 also sits at 2%, confirming broad market skepticism across the pipeline."
  - "Resolution requires a formal Iranian agreement to halt enrichment, not merely a diplomatic statement, raising the bar further."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Tucker Carlson released an interview with Iranian Foreign Minister Abbas Araghchi, who identified uranium enrichment as the core sticking point in U.S.-Iran talks."
    publisher: "Ammanuel Desta"
    published_at: "2026-12-08T13:15:11.000Z"
    source_url: "https://www.justsecurity.org/177080/early-edition-december-8-2026/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Ammanuel Desta"
        source_url: "https://www.justsecurity.org/177080/early-edition-december-8-2026/"
        retrieved_at: "2026-12-09T07:47:39+00:00"
  - type: "pm_response"
    notes: "Polymarket prices Iran uranium deal at 1% by year-end, consistent with Araghchi's public comments on the depth of the disagreement."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Ammanuel Desta: Early Edition: December 8, 2026"
    url: "https://www.justsecurity.org/177080/early-edition-december-8-2026/"
    published_at: "2026-12-08T13:15:11.000Z"
    retrieved_at: "2026-12-09T07:47:39+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
