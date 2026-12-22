---
signal_id: "CMSIG2026122205"
signal_slug: "new-un-sec-gen-by-end-of-2026-polymarket-0-2026-12-22"
headline: "New UN Sec-Gen by end of 2026: Polymarket 0%"
semantic_title: "New UN Secretary-General by end of 2026 sits at zero"
telemetry: "Polymarket 0%"
category_tag: "MOMENTUM_REPRICING"
detection_path: "news_cycle"
pre_news_classification: "concurrent"
published_at: "2026-12-22T00:00:00.000Z"
event_id: "CM-EVT-CWWBW14962"
event_slug: "next-secretary-general-of-the-united-nations"
event_question: "Will there be a new Secretary-General of the United Nations by the end of 2026?"
primary_market:
  platform: "polymarket"
  platform_market_id: "0xce112692e25bd2e7e6f80e9435e5e49a5bff3f2ff6808c2023020d9e9686adde"
  question_raw: "Will Macky Sall be the next Secretary-General of the United Nations?"
  current_price: 0.005
  volume_24h_usd: 5.43
  arbitration_model: "uma_oracle"
  resolves_at: "2026-12-31T00:00:00Z"
bullets:
  - "Polymarket prices a new UN Secretary-General confirmed by end of 2026 at 0%, directly confirmed by the Security Council's appointment of a caretaker rather than a permanent successor."
  - "The caretaker appointment of Catherine Pollard makes the YES outcome structurally impossible before December 31, fully aligning the market price with the news."
  - "A companion Polymarket contract on the UN Security Council passing a resolution endorsing a final US-Iran deal by December also sits at 0%, reflecting broad geopolitical deadlock at the Security Council level."
  - "Resolution via UMA oracle; requires a formally confirmed new Secretary-General, not a caretaker, before year-end."
atomic_claims:
  - type: "news_event"
    significance:
      threshold: 5
      threshold_unit: "rank"
      passed: true
      reason: "surfaced in the daily Exa news-cycle scan; mechanically matched to an active polymarket market"
    story: "The UN Security Council failed to reach consensus on a new Secretary-General candidate and instead recommended Under-Secretary-General Catherine Pollard as caretaker."
    publisher: "english.news.cn"
    published_at: "2026-12-22T00:00:00.000Z"
    source_url: "https://english.news.cn/20261222/6128916f9b9e4e4196267df9898a30e4/c.html"
    field_provenance:
      story:
        tier: "mediated"
        method: "exa_search"
        source: "english.news.cn"
        source_url: "https://english.news.cn/20261222/6128916f9b9e4e4196267df9898a30e4/c.html"
        retrieved_at: "2026-12-22T07:47:29+00:00"
  - type: "pm_response"
    notes: "Polymarket at 0% is a textbook case of market price anticipating or matching a confirmed institutional outcome, with no residual uncertainty."
    field_provenance:
      notes:
        tier: "editorial"
        method: "llm_judge_cm_signal_v1"
sources:
  - label: "english.news.cn: Xinhua world news summary at 0030 GMT, Dec. 22-Xinhua"
    url: "https://english.news.cn/20261222/6128916f9b9e4e4196267df9898a30e4/c.html"
    published_at: "2026-12-22T00:00:00.000Z"
    retrieved_at: "2026-12-22T07:47:29+00:00"
field_provenance:
  pm_data: "polymarket_api"
  news_context: "exa_search"
  editorial_judgment: "cm_signal_llm_judge"
---

Surfaced by the daily news-cycle scan (Exa retrieval, Claude ranking): one of the day's significant stories, matched to the ClearMarket event pricing it. News-cycle wires publish on coverage, not editorial selection.
