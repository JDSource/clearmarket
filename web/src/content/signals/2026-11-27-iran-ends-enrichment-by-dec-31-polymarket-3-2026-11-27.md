---
signal_id: "CMSIG2026112707"
signal_slug: "iran-ends-enrichment-by-dec-31-polymarket-3-2026-11-27"
headline: "Iran ends enrichment by Dec 31: Polymarket 3%"
semantic_title: "Iran ending uranium enrichment by year-end stays a long shot"
telemetry: "Polymarket 3%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-11-27T00:00:00.000Z"
event_id: "CM-EVT-4CKJ2D3T77"
event_slug: "iran-agrees-to-end-enrichment-of-uranium-by-december-31"
event_question: "Will Iran agree to end enrichment of uranium by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xff68b32e6543ae8b44ccb520604b6ea224a1bac071a186fb65f6f40949a758df"
  question_raw: " Iran agrees to end enrichment of uranium by December 31?"
  current_price: 0.029
  volume_24h_usd: 1045.30497
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket puts just 3% on Iran agreeing to end uranium enrichment by December 31, 2026, with trading volume up 44,145% day-over-day, a massive surge in activity."
  - "The volume spike signals this contract is drawing significant fresh attention, likely tied to escalating U.S. pressure and the Iran-related military actions reported this week."
  - "Despite the volume surge, the 3% price shows the market is not moving toward resolution; elevated activity reflects attention, not conviction in a deal."
  - "Companion Polymarket contract on the Iranian regime falling before 2027 sits at 2%, suggesting markets see the pressure campaign as unlikely to produce either a nuclear deal or regime change this year."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The Trump administration repositioned nuclear submarines and pressured Moscow on Ukraine while also applying pressure on India-Russia ties, in a broader campaign of geopolitical coercion."
    publisher: "link.cfr.org"
    published_at: "2026-11-27T00:00:00.000Z"
    source_url: "https://link.cfr.org/public/40979402"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "link.cfr.org"
        source_url: "https://link.cfr.org/public/40979402"
        retrieved_at: "2026-11-29T07:47:42+00:00"
  - type: "pm_response"
    notes: "Polymarket contract at 3% with verified 44,145% day-over-day volume increase per provided data; price level only reported, no directional move claimed."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "link.cfr.org: Across the Globe"
    url: "https://link.cfr.org/public/40979402"
    published_at: "2026-11-27T00:00:00.000Z"
    retrieved_at: "2026-11-29T07:47:42+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
