---
signal_id: "CMSIG2026121508"
signal_slug: "iran-ends-uranium-enrichment-by-dec-31-polymarket-0-2026-12-15"
headline: "Iran ends uranium enrichment by Dec 31: Polymarket 0%"
semantic_title: "Iran ends uranium enrichment by Dec 31 priced out"
telemetry: "Polymarket 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-15T23:43:17.000Z"
event_id: "CM-EVT-4CKJ2D3T77"
event_slug: "iran-agrees-to-end-enrichment-of-uranium-by-december-31"
event_question: "Will Iran agree to end enrichment of uranium by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xff68b32e6543ae8b44ccb520604b6ea224a1bac071a186fb65f6f40949a758df"
  question_raw: " Iran agrees to end enrichment of uranium by December 31?"
  current_price: 0.005
  volume_24h_usd: 8825.099141
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices 0% on Iran agreeing to end enrichment of uranium by December 31, 2026."
  - "Active Houthi missile and drone attacks on Saudi Arabia and tanker strikes in the Strait of Hormuz are consistent with the market's complete rejection of a near-term Iranian nuclear concession."
  - "The companion Polymarket contract on Strait of Hormuz traffic returning to normal by December 31 also sits at 0%, reinforcing the market's view that regional de-escalation is not imminent."
  - "Resolution via Polymarket's UMA oracle; the December 31 deadline leaves fewer than three weeks, making the 0% pricing essentially a reflection of physical impossibility given current conditions."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The Iran war appeared on the verge of escalation even as Trump pursued diplomacy, with Houthi strikes on Saudi Arabia and tanker attacks in the Strait of Hormuz reported."
    publisher: "link.cfr.org"
    published_at: "2026-12-15T23:43:17.000Z"
    source_url: "https://link.cfr.org/public/44962651"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "link.cfr.org"
        source_url: "https://link.cfr.org/public/44962651"
        retrieved_at: "2026-12-16T07:47:42+00:00"
  - type: "pm_response"
    notes: "Polymarket contract at 0% on Iranian enrichment halt and 0% on Hormuz normalization together present a consistent market picture: no diplomatic or military resolution to the Iran conflict is priced before year-end."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "link.cfr.org: Across the Globe"
    url: "https://link.cfr.org/public/44962651"
    published_at: "2026-12-15T23:43:17.000Z"
    retrieved_at: "2026-12-16T07:47:42+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
