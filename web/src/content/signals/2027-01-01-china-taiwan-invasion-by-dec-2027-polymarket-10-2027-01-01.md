---
signal_id: "CMSIG2027010105"
signal_slug: "china-taiwan-invasion-by-dec-2027-polymarket-10-2027-01-01"
headline: "China Taiwan invasion by Dec 2027: Polymarket 10%"
semantic_title: "China invades Taiwan by end of 2027 stays near long-shot odds"
telemetry: "Polymarket 10%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2027-01-01T00:00:00.000Z"
event_id: "CM-EVT-6C8B580738"
event_slug: "will-china-invade-taiwan-by-december-31-2027"
event_question: "Will China invade Taiwan by December 31, 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xe6d5e5da83874cd82c9b651a8a5d4fc541a800a295fb62e85124b4f5a04a4b7d"
  question_raw: "Will China invade Taiwan by December 31, 2027?"
  current_price: 0.1
  volume_24h_usd: 270901.425682
  arbitration_model: "uma_oracle"
  resolves_at: "2028-01-01T04:59:00Z"
bullets:
  - "Polymarket prices a Chinese invasion of Taiwan by December 31, 2027 at 10%, a low but non-trivial probability despite escalating US-Taiwan diplomacy."
  - "US diplomatic overture to Taiwan is the kind of provocation markets would reprice upward on if Beijing signaled military intent; 10% suggests markets are not doing so."
  - "The nearer-term contract CM-EVT-8JTM3VCFQ3 (invasion by June 30, 2027) sits at 6%, implying most of the 10% annual risk is back-loaded to H2 2027."
  - "Resolves via credible reports of Chinese military crossing into Taiwan's territorial waters or airspace in a hostile action, per Polymarket resolution criteria."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The US pursued formal diplomatic engagement with Taiwan, drawing a sharp warning from Beijing after Under Secretary of State Keith Krach arrived in Taipei."
    publisher: "justthenews.com"
    published_at: "2027-01-01T00:00:00.000Z"
    source_url: "https://justthenews.com/video/us-pursues-diplomatic-relations-taiwan-bringing-sharp-warning-china"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "justthenews.com"
        source_url: "https://justthenews.com/video/us-pursues-diplomatic-relations-taiwan-bringing-sharp-warning-china"
        retrieved_at: "2027-01-01T07:47:36+00:00"
  - type: "pm_response"
    notes: "Polymarket prices the December 2027 contract at 10% and the June 2027 contract at 6%; the 4-point spread reflects H2-weighted risk."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "justthenews.com: U.S. pursues diplomatic relations with Taiwan, bringing sharp warning"
    url: "https://justthenews.com/video/us-pursues-diplomatic-relations-taiwan-bringing-sharp-warning-china"
    published_at: "2027-01-01T00:00:00.000Z"
    retrieved_at: "2027-01-01T07:47:36+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
