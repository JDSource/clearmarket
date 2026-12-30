---
signal_id: "CMSIG2026122901"
signal_slug: "us-invades-cuba-in-2026-polymarket-2-2026-12-29"
headline: "US invades Cuba in 2026: Polymarket 2%"
semantic_title: "US invasion of Cuba stays a long shot despite strikes"
telemetry: "Polymarket 2%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-29T14:33:01.000Z"
event_id: "CM-EVT-ZNL8RFZSL4"
event_slug: "will-the-us-invade-cuba-in-2026"
event_question: "Will the U.S. invade Cuba in 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x80ebf0a88a44bf737d4047b3accd7108285c69b84257e5c684bdc4c715c81139"
  question_raw: "Will the U.S. invade Cuba in 2026?"
  current_price: 0.02
  volume_24h_usd: 681898.36736
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices only a 2% chance the US invades Cuba in 2026, despite confirmed airstrikes on Havana."
  - "Markets draw a sharp distinction between a targeted strike and a full invasion, holding the invasion contract near zero."
  - "A companion unpriced candidate 'Will there be US military action against Cuba by 2026?' is now moot given confirmed strikes; the invasion contract is the live threshold."
  - "Polymarket resolves via UMA oracle; full ground invasion would be required to settle YES, raising the resolution bar well above the current strike campaign."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The UN Security Council held an emergency session after US military strikes hit a naval shipyard in Havana, with no action taken by the body."
    publisher: "The Associated Press"
    published_at: "2026-12-29T14:33:01.000Z"
    source_url: "https://apnews.com/article/cuba-us-attack-united-nations-923b16829c5e6d42dd30a79a810ef895"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "The Associated Press"
        source_url: "https://apnews.com/article/cuba-us-attack-united-nations-923b16829c5e6d42dd30a79a810ef895"
        retrieved_at: "2026-12-30T07:47:36+00:00"
  - type: "pm_response"
    notes: "Polymarket's UMA-resolved invasion contract stays at 2% even as airstrikes are confirmed, signaling the market sees no path to ground action before year-end."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "The Associated Press: The Latest: UN debates the US strike on Cuba as world leaders denounce"
    url: "https://apnews.com/article/cuba-us-attack-united-nations-923b16829c5e6d42dd30a79a810ef895"
    published_at: "2026-12-29T14:33:01.000Z"
    retrieved_at: "2026-12-30T07:47:36+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
