---
signal_id: "CMSIG2026120306"
signal_slug: "strait-of-hormuz-traffic-normal-by-dec-31-polymarket-2-2026-12-03"
headline: "Strait of Hormuz traffic normal by Dec 31: Polymarket 2%"
semantic_title: "Strait of Hormuz traffic returning to normal by year-end stays unlikely"
telemetry: "Polymarket 2%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-03T05:43:04.000Z"
event_id: "CM-EVT-LCPV825X09"
event_slug: "strait-of-hormuz-traffic-returns-to-normal-by-december-31"
event_question: "Will Strait of Hormuz traffic return to normal by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5c79dfde05559b79a9cb9f7c4187e4d49632dd042572ae676952f812732591cc"
  question_raw: "Strait of Hormuz traffic returns to normal by December 31?"
  current_price: 0.017
  volume_24h_usd: 10021.823055
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices only a 2% chance Strait of Hormuz traffic returns to normal by December 31, 2026."
  - "Iran's explicit threat to hit Gulf energy infrastructure is consistent with this near-zero probability; the market sees little near-term de-escalation."
  - "Trump's statement that he is no longer seeking an Iran deal, reported in Story 25, reinforces the low probability of a rapid diplomatic resolution."
  - "Resolves via UMA oracle; 'normal traffic' likely requires a verifiable and sustained return to pre-conflict transit levels."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Iran threatened to strike Gulf energy infrastructure regionwide if its own energy sites are attacked, escalating tensions over the Strait of Hormuz."
    publisher: "Anniek Bao"
    published_at: "2026-12-03T05:43:04.000Z"
    source_url: "https://www.cnbc.com/2026/12/03/iran-war-trump-hormuz-oil-.html"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Anniek Bao"
        source_url: "https://www.cnbc.com/2026/12/03/iran-war-trump-hormuz-oil-.html"
        retrieved_at: "2026-12-03T07:47:44+00:00"
  - type: "pm_response"
    notes: "Polymarket contract, resolved by UMA oracle; at 2% the market treats Hormuz normalization as a remote tail event given active Iranian escalation rhetoric."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Anniek Bao: Iran threatens to retaliate regionwide if its energy sites are hit"
    url: "https://www.cnbc.com/2026/12/03/iran-war-trump-hormuz-oil-.html"
    published_at: "2026-12-03T05:43:04.000Z"
    retrieved_at: "2026-12-03T07:47:44+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
