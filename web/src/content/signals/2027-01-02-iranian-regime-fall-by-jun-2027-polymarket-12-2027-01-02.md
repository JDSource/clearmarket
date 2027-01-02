---
signal_id: "CMSIG2027010201"
signal_slug: "iranian-regime-fall-by-jun-2027-polymarket-12-2027-01-02"
headline: "Iranian regime fall by Jun 2027: Polymarket 12%"
semantic_title: "Iranian regime collapse by June 2027 stays a long shot at 12%"
telemetry: "Polymarket 12%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2027-01-02T00:00:00.000Z"
event_id: "CM-EVT-CLY42B2HF4"
event_slug: "will-the-iranian-regime-fall-by-june-30-2027"
event_question: "Will the Iranian regime fall by June 30, 2027?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x5978e9f3378aac2f872df57b05c750bb21907e81f174d634c65caacbacc43d0f"
  question_raw: "Will the Iranian regime fall by June 30, 2027?"
  current_price: 0.12
  volume_24h_usd: 255783.107579
  arbitration_model: "uma_oracle"
  resolves_at: "2027-07-01T03:59:00Z"
bullets:
  - "Polymarket puts only 12% on the Iranian regime falling by June 30, 2027, despite dramatic strike escalation."
  - "Trading volume on the Polymarket contract surged 41,592% day over day, signaling intense fresh attention but no consensus shift toward regime collapse."
  - "Markets are pricing regime continuity as the base case even as US-Israel operations resume at scale after months of relative quiet."
  - "A companion question on whether the US invaded Iran before 2027 (CM-EVT-WD982793G1) carries no live price, leaving the near-term invasion framing unquantified."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The US and Israel launched fresh joint strikes on Iran, with Trump claiming Iran's supreme leader may be dead after a US strike, as Iran retaliated with missile waves."
    publisher: "Heba Habib, Daniel Khalili-Tari"
    published_at: "2027-01-02T00:00:00.000Z"
    source_url: "https://www.aljazeera.com/news/liveblog/2027/1/2/iran-war-live-us-israel-launch-fresh-air-strikes-as-blasts-rock-iran"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Heba Habib, Daniel Khalili-Tari"
        source_url: "https://www.aljazeera.com/news/liveblog/2027/1/2/iran-war-live-us-israel-launch-fresh-air-strikes-as-blasts-rock-iran"
        retrieved_at: "2027-01-02T07:47:48+00:00"
  - type: "pm_response"
    notes: "The Polymarket contract on Iranian regime collapse by June 30, 2027 resolves via uma_oracle; extraordinary volume surge confirms the news is driving engagement, but the 12% print shows traders are not pricing imminent regime change."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Heba Habib, Daniel Khalili-Tari: Iran war live: Trump says Iran’s supreme leader may be dead after US s"
    url: "https://www.aljazeera.com/news/liveblog/2027/1/2/iran-war-live-us-israel-launch-fresh-air-strikes-as-blasts-rock-iran"
    published_at: "2027-01-02T00:00:00.000Z"
    retrieved_at: "2027-01-02T07:47:48+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
