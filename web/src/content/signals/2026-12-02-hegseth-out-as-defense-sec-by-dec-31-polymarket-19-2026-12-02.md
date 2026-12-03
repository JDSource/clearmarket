---
signal_id: "CMSIG2026120208"
signal_slug: "hegseth-out-as-defense-sec-by-dec-31-polymarket-19-2026-12-02"
headline: "Hegseth out as Defense Sec by Dec 31: Polymarket 19%"
semantic_title: "Pete Hegseth departing as Defense Secretary by year-end stays a low but live bet"
telemetry: "Polymarket 19%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-02T08:00:12.000Z"
event_id: "CM-EVT-JWSH7Q94S8"
event_slug: "pete-hegseth-out-as-secretary-of-defense-by-december-31"
event_question: "Will Pete Hegseth be out as Secretary of Defense by December 31?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0x0fcfcfc35d71424c0693c717d2e3bc9b8992910835d124d80cd2f01498f1d3dc"
  question_raw: "Pete Hegseth out as Secretary of Defense by December 31?"
  current_price: 0.19
  volume_24h_usd: 103448.77131700002
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices a 19% chance Secretary of Defense Pete Hegseth is out of his role by December 31, 2026."
  - "Active conflict across multiple theaters, including Iran, Lebanon, and Yemen, keeps Cabinet departure risk elevated as a live minority bet."
  - "Related Polymarket contracts show RFK Jr. out by December 31 at 12% and Commerce Secretary Howard Lutnick at 13%, flagging a broader Cabinet attrition theme."
  - "Resolves via UMA oracle; settlement likely requires a confirmed public resignation, termination, or departure announcement before year-end."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "Amid ongoing U.S.-Iran hostilities, Houthi attacks on Yemen, and UN accusations of Israeli war crimes in Lebanon, Trump said he is no longer seeking an Iran deal."
    publisher: "Frank Andrews"
    published_at: "2026-12-02T08:00:12.000Z"
    source_url: "https://www.cbsnews.com/live-updates/iran-war-us-trump-strikes-economy/"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "Frank Andrews"
        source_url: "https://www.cbsnews.com/live-updates/iran-war-us-trump-strikes-economy/"
        retrieved_at: "2026-12-03T07:47:44+00:00"
  - type: "pm_response"
    notes: "Polymarket binary contract, resolved by UMA oracle; at 19% the market treats a Hegseth departure as a meaningful but minority probability through year-end."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "Frank Andrews: U.N. accuses Israel of war crimes in Lebanon as Houthis kill dozens of"
    url: "https://www.cbsnews.com/live-updates/iran-war-us-trump-strikes-economy/"
    published_at: "2026-12-02T08:00:12.000Z"
    retrieved_at: "2026-12-03T07:47:44+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
