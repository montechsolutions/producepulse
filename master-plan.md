# Produce Pulse — Hyper-Advisory Board: Master Plan

**Panel verdict up front (Skeptic-in-Residence leads):** the design is over-built and the evidence is under-built (see the strategy evaluation — 6 chats, 0 code, 0 users). This plan therefore does one thing: convert three months of locked design into a *clickable, cross-referential mockup* on realistic data, structured so the real-data swap is a per-source edit. Every artifact below is grounded in project evidence; inference and recommendation are flagged.

---

## 1. Functions — what the hub *does*

- **Ingest** — pull from six source types (market price, weather, trade flow, ERP internal, PowerApps QA, science library) on independent cadences. *[evidence: 4-tier capture layer, chats 1/6]*
- **Normalize** — land every source into a common typed schema keyed on commodity + date + origin. *[evidence: split external schema, staging layer, chat 1]*
- **Relate** — resolve commodity ↔ origin ↔ supplier ↔ source ↔ signal so any entity reaches its neighbors. *[inference from hub reframing]*
- **Compute (deterministic)** — pre-calculate margin, and the **effective cost = raw price ÷ yield** lens, ahead of query time. *[evidence: compound-loss yield watch, chat 6]*
- **Forecast (pre-compute ML)** — project price, yield, and sales forward; write predicted values + threshold breaches. *[evidence: ML layer placed in pre-compute tier, chat 6]*
- **Alert** — fire margin-at-risk / price-spike / yield-drop / quality / staleness alerts from computed + forecast values. *[evidence: margin-at-risk collision logic, chat 6]*
- **Retrieve (RAG)** — chunk/embed the science library, retrieve top-k relevant chunks per question. *[evidence: sqlite-vec + Voyage, chat 6]*
- **Synthesize (agent)** — thin Sonnet layer narrates/diagnoses over pre-computed values + retrieved knowledge; owns no number it could get wrong. *[evidence: tier-4 agent, chat 6]*
- **Visualize** — render trends, margins, origin map, ingestion health as consumption surfaces. *[evidence: commodity detail + origin map + mockups, chat 6]*
- **Curate content** — produce the weekly brief, wire items, learn cards, desk notes. *[evidence: 4 DB artifacts, chat 6]*
- **Gate freshness** — hold stale figures behind a staleness gate tied to source sync status. *[evidence: operational-tempo freshness tier, chat 6]*
- **Instrument** — log every query, intent, and cost. *[recommendation: closes the measurement gap from the strategy eval]*
- **Isolate tenants** — keep internal data tenant-scoped while external intelligence is shared. *[evidence: multi-tenant boundary, chats 3/5]*

## 2. Features — user-facing, by surface

**Dashboard (the Pulse)**
- Live alert feed ranked by severity, with commodity + one-line cause.
- "Margin movers this week" — top down/up commodities by WoW margin delta.
- Freshness/staleness gate banner driven by source sync status.
- Headline stat strip (commodities tracked, open alerts, avg margin, sources green).
- Pulse sparkline motif (the heartbeat signature) as ambient market-tempo indicator.

**Commodity Detail**
- Science profile panel (physiology, defects, chilling threshold, weather→quality chain).
- 90-day price chart with spike markers and origin toggle.
- **Effective-cost / yield watch** card: raw price ÷ yield → effective cost, WoW.
- Origin map (this commodity's growing regions + current weather anomaly flags).
- Stock/inventory panel with staleness indicator.
- Related alerts, quality issues, wire items, and learn cards for the commodity.

**Ask / Agent**
- Plain-language question box over the whole hub.
- Answer with cited data + inline mini-viz; suggested canonical questions.
- Query history with cost per query.

**Weekly Pulse Brief**
- Rendered executive report: summary, down-movers, up-movers, referenced alerts, freshness note.
- Export/share affordance.

**The Wire**
- Three lanes (Market / Produce / Logistics), mango standing feature pinned.
- Lane filter; commodity-linked items deep-link to detail.

**Desk Notes**
- Operational issues log; create note tagged short/load/delay/quality/general, commodity-attached.
- Resolve/reopen; threaded discussion where the agent participates.

**Sources / Ingestion Health** *(the data-hub surface)*
- Source registry with status, cadence, last-sync, record count.
- Per-source ingestion run log with failures surfaced.

**Alerts inbox**
- Full alert list with type/severity filters and acknowledge/resolve.

**Learn / Did You Know** *(v1.1)*
- Card wheel, five/day cap, four category filters.

## 3. Top 10 user stories — end user

- As a **buyer**, I want to see what's margin-at-risk this week, so that I act before the squeeze lands. *AC: dashboard lists every commodity with an open `margin_at_risk` alert, cause visible.*
- As a **buyer**, I want to know a commodity's effective cost (not just raw price), so that I price and negotiate on true cost. *AC: detail shows raw ÷ yield = effective cost with WoW delta.*
- As a **buyer**, I want to ask "why is broccoli margin down?" in plain language, so that I get the cause without digging. *AC: agent answer cites cost, yield, and price rows.*
- As an **ops lead**, I want a running log of receiving/quality issues by commodity, so that recurring problems surface. *AC: desk notes filter by tag + commodity; quality issues link in.*
- As an **ops lead**, I want the agent to weigh in on a live issue (e.g. warm honeydew load), so that I get a science-grounded call fast. *AC: note thread shows an agent message referencing the science profile.*
- As a **buyer**, I want the 90-day price trend with the spike marked, so that I judge whether today's number is an outlier. *AC: chart renders series + spike annotation from `price_records`.*
- As a **buyer**, I want to know where a commodity is sourced and the weather there, so that I anticipate supply risk. *AC: origin map + weather anomaly flags for the commodity's origins.*
- As an **exec**, I want a one-screen weekly brief, so that I grasp margin movement in two minutes. *AC: pulse brief renders summary + up/down movers + referenced alerts.*
- As a **buyer**, I want to skim the Wire by lane, so that I catch market/logistics changes relevant to me. *AC: three lanes filter independently; mango feature pinned.*
- As any **user**, I want to learn one useful thing about produce science, so that I make better calls over time. *AC: learn card shows title/body/category, five/day cap.*

## 4. Top 10 user stories — developer / under the hood

- As a developer, I need every screen to read through a single `dataLayer.get(entity, params)`, so that mock → real is a per-source edit. *Approach: thin data layer; no direct JSON imports in components (see README).*
- As a developer, I need mock JSON shapes to equal the real schema, so that the store is a `CREATE TABLE` mirror. *Approach: data dictionary is the contract; SQLite tables mirror fields.*
- As a developer, I need effective cost pre-computed server-side, so that the UI never divides and can't drift. *Approach: `effective_cost_cad` written at ingest/pre-compute; component displays only.*
- As a developer, I need alerts derived from computed + forecast values, so that the agent narrates rather than calculates. *Approach: deterministic alert job writes `alerts` rows; agent reads.*
- As a developer, I need the science library chunked and embedded, so that retrieval feeds only relevant context to the agent. *Approach: Voyage embeddings → sqlite-vec; retrieve top-k by section + metadata filter.*
- As a developer, I need internal data tenant-scoped and external data shared, so that multi-tenant is a filter, not a rewrite. *Approach: internal entities carry tenant scope in `load()`; external files stay global; no internal field in a shared file.*
- As a developer, I need each external API behind its own fetcher writing to a common table, so that adding/replacing a source is isolated. *Approach: pluggable fetchers subpackage (chat 1); one module per source_id.*
- As a developer, I need a freshness/staleness flag on sources, so that the UI can gray stale figures. *Approach: `sources.status` + `last_sync`; gate reads these.*
- As a developer, I need every query logged with intent + cost, so that adoption and spend are measurable. *Approach: `query_log` table written on each agent call.*
- As a developer, I need a canonical query catalog mapped to data layers, so that I can prove the model answers every real question. *Approach: `canonical_queries` doubles as acceptance test; each entry lists required files.*

---

## 5. The Master Plan

### 5.1 Architecture (data-hub layers)

```
SOURCES            USDA MMN · Open-Meteo · GATS · CIMT · D365/ERP · PowerApps QA · Obsidian science vault
   │               (six fetchers, independent cadence)
INGESTION          one fetcher per source → normalize → land in common typed schema
   │
NORMALIZED STORE   SQLite tables (mock: JSON files with identical shapes)
   │               commodity-keyed facts + reference entities
SEMANTIC/METRICS   deterministic: margin + effective_cost (raw ÷ yield)
   │               ML pre-compute: price/yield/sales forecasts → alerts
KNOWLEDGE (RAG)    science library → chunk → Voyage embed → sqlite-vec → top-k retrieval
   │
AGENT (thin)       Sonnet: narrate/diagnose over metrics + retrieved chunks; owns no raw number
   │
UI SURFACES        Dashboard · Commodity Detail · Ask · Pulse Brief · Wire · Desk Notes · Sources · Alerts · Learn
```
All screens read through the data layer only. The agent reads pre-computed values; it never does arithmetic. *[evidence: consistent across chats 1/6]*

### 5.2 Mock data model

27 files, 5,809 rows, 0 dangling refs. Full field-level spec in the **data dictionary**; contract in the **README**. Hub root = `commodities`; geography = `origins`; ingestion = `sources`; the plant = `facility`. Key computed field: `effective_cost_cad = contract_rate ÷ (yield/100)`, pre-computed in `internal_cost` and `margin_snapshots`. Operational entities `inventory` (stock snapshots) and `inbound_loads` (in-transit) carry the sharpest data; `forecast_accuracy` is the model-trust surface; `alerts` carry a pre-computed `rank_score` + `ask_seed`. Content artifacts (`pulse_briefs`, `learn_cards`, `wire_items`, `issue_notes`) and instrumentation (`canonical_queries`, `query_log`) included. Every value carries a **provenance class** (hard-signal / pre-computed / science / inference).

### 5.3 Module / screen inventory + priority

| Screen | Purpose | Priority |
|---|---|---|
| Pulse (front page) | Ranked stories (action verbs) + on-plan collapse + insights + alert rail — the daily open | **NOW** |
| Commodity Detail | The deep view: stock + effective cost + price + origin map (inbound arc + DC) + inbound loads + science + trust | **NOW** |
| Ask / Agent | Plain-language query over the hub, provenance-typed answers — the core value | **NOW** |
| Weekly Pulse Brief | Rendered exec report | **NOW** |
| Receiving Check | Inspection guidance = origin weather + defect atlas (QA front door) | **NEXT** |
| Diagnose | Photo → defect atlas → mechanism + context + rule-out (the vision use case) | **NEXT** |
| Sales | Pricing by commodity + sell-through | **NEXT** |
| Sources / Ingestion Health | The data-hub surface — proves it's a hub | **NEXT** |
| The Wire | 3-lane operational news | **LATER** |
| Desk Notes | Operational issue log w/ agent | **LATER** |
| Alerts inbox | Full alert management | **LATER** |
| Learn / Did You Know | Card wheel | **LATER (v1.1)** |

### 5.4 CD build sequence (phase by phase)

- **Phase 0 — Shell.** Load 27 JSON files; implement `dataLayer.js`; global theme tokens (locked identity); app frame (nav rail + header + content + alert rail); the `<ProvChip>` / `<DataLayerLabel>` / `<PulseLine>` primitives. *No screen logic yet.*
- **Phase 1 — Pulse (Prompt 1).** Ranked stories + on-plan + insights + rail read end-to-end.
- **Phase 2 — Commodity Detail (Prompt 2).** The showpiece; proves cross-entity resolution (stock + price + cost + origin/loads + science + trust on one screen).
- **Phase 3 — Ask/Agent (Prompt 3).** Provenance-typed mocked answers keyed to `canonical_queries`.
- **Phase 4 — Pulse Brief (Prompt 4).** Renders the report object.
- **Phase 5 — Receiving (Prompt 8) + Diagnose (Prompt 9).** The QA + vision differentiators.
- **Phase 6 — Sales (Prompt 10) + Sources (Prompt 5).**
- **Phase 7 — Wire (Prompt 6) + Desk Notes (Prompt 7)**, then Alerts inbox, then **Learn** (v1.1).

Rule enforced by the panel: **no new design features enter the doc until Phases 0–4 render.** (Directly addresses the "perpetual design loop" risk.)

### 5.5 Mock → real refactor path

The seam is `load()` inside the data layer (README §"exactly what changes"). Real swap, per source:
1. Create SQLite tables that mirror the JSON shapes (dictionary = DDL).
2. Replace each fetcher: USDA MMN, Open-Meteo, GATS, CIMT → write to their tables. D365 + PowerApps export → internal tables.
3. Move `effective_cost` + margin into the deterministic pre-compute job (already server-side by contract).
4. Stand up Prophet/scikit forecast job → `forecasts` + `alerts`.
5. Point science `getOne`/retrieval at Voyage→sqlite-vec.
6. Wire the real Sonnet agent to read metrics + retrieved chunks; log to `query_log`.
Call sites and component code do not change — that is the entire point of the structure.

### 5.6 Top risks + recommended default (build-phase)

| Risk | Default decision | Trade-off |
|---|---|---|
| Mockup drifts from real schema | Freeze the data dictionary as the single schema contract now | Slight rigidity; worth it for a free refactor |
| Perpetual design loop returns | Hard gate: Phases 0–4 render before any new feature | Some good ideas wait |
| Agent answers hard to mock convincingly | Key mocked answers to `canonical_queries` only; label as demo | Ask screen looks scripted until real agent lands |
| Effective-cost logic leaks into UI | Keep it pre-computed in data; UI never divides | One more pre-compute field to maintain |
| Tenant boundary blurs in mock | No internal field in any shared file (already enforced) | None |
| Origin map cost/complexity in CD | Use static coordinate plotting from `origins.lat/lon`, no live tiles v1 | Less polish; fine for mockup |
| Scope: all 58 commodities | Mock 24 representative across families | Coverage gaps invisible in demo; acceptable |

---

**Panel close:** build Phases 0–4 exactly as specified, on this data, and you will have — for the first time in this project — something a buyer can click. That artifact is worth more than any further design refinement.
