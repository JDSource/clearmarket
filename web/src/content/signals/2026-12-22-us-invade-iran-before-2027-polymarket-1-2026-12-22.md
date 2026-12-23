---
signal_id: "CMSIG2026122207"
signal_slug: "us-invade-iran-before-2027-polymarket-1-2026-12-22"
headline: "US invade Iran before 2027: Polymarket 1%"
semantic_title: "US invasion of Iran before 2027 stays a long shot"
telemetry: "Polymarket 1%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-22T13:15:18.000Z"
event_id: "CM-EVT-WD982793G1"
event_slug: "will-the-us-invade-iran-before-2027"
event_question: "Will the U.S. invade Iran before 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5db999fad322cea2914535aae5517060c3f80ad6d8c0231cde2124a434d16846"
  question_raw: "Will the U.S. invade Iran before 2027?"
  current_price: 0.007
  volume_24h_usd: 187083.911944
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket contract on the US invading Iran before 2027 sits at 1%."
  - "US warnings of rapid escalation and Hormuz clashes are live news, yet the market holds the invasion probability near zero, treating rhetoric as distinct from military commitment."
  - "A companion Polymarket contract on the Iranian regime falling before 2027 sits at 0%, suggesting markets see no near-term resolution to the standoff in either direction."
  - "Resolution: Polymarket UMA oracle settles on whether the US conducts a formal military invasion of Iran before the 2027 cutoff."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Just Security's Early Edition noted US warnings of rapidly escalating Iran hostilities and ongoing Hormuz clashes heading into the holiday period."
    publisher: "Ammanuel Desta"
    published_at: "2026-12-22T13:15:18.000Z"
    source_url: "https://www.justsecurity.org/180354/early-edition-december-22-2026/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Ammanuel Desta"
        source_url: "https://www.justsecurity.org/180354/early-edition-december-22-2026/"
        retrieved_at: "2026-12-23T07:47:24+00:00"
  - type: "pm_response"
    notes: "Polymarket at 1% holds despite escalating Hormuz headlines, pricing the conflict as contained below the invasion threshold."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Ammanuel Desta: Early Edition: December 22, 2026"
    url: "https://www.justsecurity.org/180354/early-edition-december-22-2026/"
    published_at: "2026-12-22T13:15:18.000Z"
    retrieved_at: "2026-12-23T07:47:24+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
