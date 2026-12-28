---
signal_id: "CMSIG2026122605"
signal_slug: "mcconnell-exits-senate-before-term-polymarket-0-2026-12-26"
headline: "McConnell exits Senate before term: Polymarket 0%"
semantic_title: "McConnell Senate departure before term ends priced near zero"
telemetry: "Polymarket 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "lagging"
published_at: "2026-12-26T12:38:18.000Z"
event_id: "CM-EVT-9DBYNLBPG3"
event_slug: "will-mitch-mcconnell-resign-from-the-senate-before-his-term-ends"
event_question: "Will Mitch McConnell step down from the Senate before his term ends?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x15d2e66dcf1d63c5695d6d0e9e2f8e06dd246d00fd5dfc254f2b22baa33bfa1b"
  question_raw: "Mitch McConnell steps down from Senate before his term ends?"
  current_price: 0.003
  volume_24h_usd: 20138.212006
  arbitration_model: "uma_oracle"
  resolves_at: "2027-01-03T00:00:00Z"
bullets:
  - "The Polymarket contract on McConnell stepping down before his term ends sits at 0%, with volume up 10,610% day over day, an extraordinary surge tied to his announced retirement."
  - "NPR confirms McConnell's departure at Congress's close; the 0% price likely reflects that the event either already resolved NO (term expiry vs. mid-term resignation) or the oracle ruled on the specific 'step down before term' framing."
  - "The resolution mechanic, whether a planned retirement at term's end counts as 'stepping down before his term ends', is the key settlement edge case for the UMA oracle."
  - "No companion markets with live prices are available to cross-check the resolution read."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "NPR reports Senator Mitch McConnell retired at the close of the 119th Congress, with the 119th Congress ending this week."
    publisher: "Scott Simon"
    published_at: "2026-12-26T12:38:18.000Z"
    source_url: "https://www.npr.org/2026/12/26/nx-s1-6088738/week-in-politics-congress-passes-chips-export-bill-pelosi-and-mcconnell-retire"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Scott Simon"
        source_url: "https://www.npr.org/2026/12/26/nx-s1-6088738/week-in-politics-congress-passes-chips-export-bill-pelosi-and-mcconnell-retire"
        retrieved_at: "2026-12-28T07:47:31+00:00"
  - type: "pm_response"
    notes: "Polymarket resolves via UMA oracle; the volume spike at 0% suggests the market is settling or has settled, hinging on the exact definition of 'before term ends.'"
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Scott Simon: Week in Politics:Congress passes chips export bill; Pelosi and McConne"
    url: "https://www.npr.org/2026/12/26/nx-s1-6088738/week-in-politics-congress-passes-chips-export-bill-pelosi-and-mcconnell-retire"
    published_at: "2026-12-26T12:38:18.000Z"
    retrieved_at: "2026-12-28T07:47:31+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
