# Produce Pulse — Claude Design Build Prompts

Copy-paste one prompt at a time into Claude Design, in order. Prompt 0 establishes the design system + data layer and MUST be built first; every later prompt inherits it. Each prompt is self-contained. The visual identity is **locked from prior design work** — do not re-decide it.

Data files referenced by name live in `/data/*.json` (see the data dictionary). Components read only through `dataLayer.get/getOne/related` (see README) — never import JSON directly.

---

# PROMPT 0 — Design System + App Shell + Data Layer

Build the foundation for an internal produce-intelligence platform called **Produce Pulse**, used by procurement buyers, operations staff, and executives at a fresh-cut produce processor. This prompt sets up the theme, the app frame, and the data layer. Build NO screen content yet — just the shell with an empty content area.

## Data layer (build exactly this)
Create `lib/dataLayer.js`. Components access data ONLY through it. Never import a JSON file inside a component.
```js
const cache = {};
async function load(entity){ if(!cache[entity]) cache[entity]=await fetch(`/data/${entity}.json`).then(r=>r.json()); return cache[entity]; }
export const dataLayer = {
  async get(entity,{where={},sort=null,limit=null}={}){ let rows=await load(entity);
    for(const [k,v] of Object.entries(where)) rows=rows.filter(r=>r[k]===v);
    if(sort) rows=[...rows].sort((a,b)=>(a[sort.key]>b[sort.key]?1:-1)*(sort.dir==='desc'?-1:1));
    if(limit) rows=rows.slice(0,limit); return rows; },
  async getOne(entity,id){ return (await load(entity)).find(r=>r.id===id)||null; },
  async related(entity,key,id){ return (await load(entity)).filter(r=>r[key]===id); },
};
```
Load these 27 files as project data: commodities, origins, suppliers, facility, users, sources, ingestion_runs, price_records, weather_signals, trade_flows, sales_orders, quality_issues, inventory, inbound_loads, internal_yield, internal_cost, margin_snapshots, forecasts, forecast_accuracy, alerts, science_profiles, pulse_briefs, learn_cards, wire_items, issue_notes, canonical_queries, query_log.

## Color tokens (CSS variables — use these exact hex, no substitutions)
```
--paper:#F4F0E6; --paper-panel:#FCFAF4; --dark:#1E1B16;
--ink:#1A1A17; --ink-soft:#4A453C; --ink-mute:#8A8272;
--gold:#C4922E; --gold-bright:#E0A93F; --gold-wash:#F0E4C8;
--line:#DDD5C4; --line-strong:#C9BFA8;
--good:#4A7A4E; --good-wash:#E4EDE2;
--watch:#C4922E; --watch-wash:#F3E8CC;
--risk:#B4463C; --risk-wash:#F2DDD8;
```
Page background is `--paper`. Cards are `--paper-panel` with a 1px `--line` border. Nav rail and dark surfaces are `--dark`.

## Typography (load these three Google fonts)
- **Newsreader** (serif) — display/headlines. Weights 400, 500, 600.
- **Public Sans** (sans) — all UI and body. Weights 400, 500, 600, 700.
- **IBM Plex Mono** (mono) — ALL numeric values, prices, percentages, dates, IDs, and eyebrow labels. Weights 400, 500.

Type scale (size/line-height/family/weight):
```
Display 40/44 Newsreader 500      H1 30/36 Newsreader 500
H2 22/28 Newsreader 500           H3 16/22 Public Sans 600
Body 14/21 Public Sans 400        Small 13/18 Public Sans 400
Eyebrow 11/14 IBM Plex Mono 500 · uppercase · letter-spacing .08em · color --ink-mute
Metric-lg 28/32 IBM Plex Mono 500 Data-inline 13/18 IBM Plex Mono 500
```

## Spacing / radius / elevation
Spacing scale (px): 4, 8, 12, 16, 24, 32, 48, 64. Radius: `--r-sm:4px` (inputs/chips), `--r-md:6px` (cards), `--r-lg:8px` (logo/modals). Shadows only on overlays/hover: `--shadow-md:0 2px 8px rgba(26,26,23,.08)`. Everywhere else use hairline borders, not shadows.

## Iconography
Lucide icons only, 1.5px stroke, `currentColor`, no fills. No emoji. **No illustrated or photographic produce imagery anywhere in the app** — this is a deliberate brand rule.

## Provenance chips + data-layer labels (build these primitives — used everywhere)
Two reusable primitives that make the architecture legible and build trust. They appear on nearly every screen.
- **`<DataLayerLabel>`** — a tiny IBM Plex Mono 11px `--ink-mute` caption placed top-right of every data panel, naming the file(s) behind it, e.g. "margin_snapshots · alerts". Use the exact strings given per panel in later prompts.
- **`<ProvChip class>`** — a small pill typing a value's evidence. Four classes with fixed dot colors: **hard-signal** `--good`, **pre-computed** `--gold`, **science** `#5B7C9E` (a muted slate — add as `--science:#5B7C9E`), **inference** `--ink-mute`. Chip = colored dot + label (Eyebrow). A **provenance legend** (the four chips in a row) appears on the Ask screen and can appear as a small footer key elsewhere.
- Architectural promise the labels encode (use these phrasings verbatim where noted): science panels say "retrieved (RAG), not re-synthesized"; forecast/insight panels say "staged values · agent references, never plots"; the brief says "authored at seed". The agent **references** hard-signal and pre-computed values; it never re-derives or plots them. Only `inference` is the model talking.

## Signature element — the pulse line
An ECG/heartbeat line in `--gold-bright` is the brand motif. Implement as a reusable inline SVG component `<PulseLine>`: a flat horizontal baseline with one heartbeat spike. Uses:
1. Inside the logo mark.
2. In the header as a thin animated "market pulse" that sweeps left→right on a 4s loop.
3. As a section divider (flat line, single spike) between major panel groups.
Motion: gentle sweep; under `prefers-reduced-motion` render a static line. Spend brand boldness HERE and keep everything else quiet.

## Logo
Dark rounded square (`--dark`, `--r-lg`, 32×32) containing the gold `<PulseLine>`. Wordmark beside it: "Produce" in Public Sans 400 `--ink-soft` + "Pulse" in Newsreader 500 `--ink`. Not italic.

## App frame
- **Left nav rail**: `--dark` background, fixed, 72px wide (icon-only), expands to 220px on hover or when a toggle is clicked (label appears right of each icon in Public Sans 500, color `#E8E2D4`). Logo mark pinned top (32px padding), with "GOLDEN YIELD" in Eyebrow `#B8B0A0` beneath the wordmark when expanded. A "SURFACES" section label (Eyebrow) above the nav items. Nav items top-to-bottom with Lucide icons: Pulse (`activity`), Commodities (`sprout`), Sales (`receipt`), Receiving (`package-check`), Diagnose (`scan-search`), Ask (`message-circle`), Brief (`file-text`), Wire (`radio`), Desk Notes (`clipboard-list`), Sources (`database`). Active item: 3px `--gold-bright` left border + icon/label in `--gold-bright`. Inactive icons `#B8B0A0`. **Cost badge** pinned above the user avatar (only when expanded): a small block reading "Sonnet · residual only" (Eyebrow, `--gold-bright` dot) + "under $3 CAD / mo · pre-baked" (Small, `#B8B0A0`). User avatar circle pinned bottom.
- **Header**: 56px tall, `--paper`, 1px `--line` bottom border. Left: screen title (H2 Newsreader) + optional breadcrumb (Small, `--ink-mute`). Right, in a row: global search input (240px, `--paper-panel`, `--r-sm`, placeholder "Search commodities, notes, sources…", `search` icon); a **freshness pill** (see below); "DATA FRESH · Mon Jun 29" (Data-inline, `--good` dot). User name (Small).
- **Content area**: max-width 1440px centered, 32px page padding, 12-column grid with 24px gutter.
- **Persistent alert rail** (right side, 300px, `--paper` with 1px `--line` left border, hidden <1280px): shown on Pulse and Commodity Detail. Header "Active alerts" + count + caption "op_alert + ml_alert · click to ask". Body: `alerts` where `status!=='resolved'`, sorted by `rank_score` desc — each is a **button** (tag + commodity + age + message, 2-line) that on click navigates to Ask **pre-filled with that alert's `ask_seed`**. Footer block "Freshness — last update per layer": one row per data layer group (Market, Weather, Internal, Science) with a dot + relative time (derive from `sources.last_sync`). Rail footer note (Small, `--ink-mute`): "Intelligence is pre-baked at seed time. The live agent reads canonical summaries — one voice, near-zero cost."
- **Freshness pill**: rounded chip. Reads `sources` — if all `status==='green'` show green dot + "All sources current" (`--good`, `--good-wash`); if any `amber`/`red` show amber dot + "N source(s) syncing" (`--watch`, `--watch-wash`).

## Responsive
≥1024px: full rail + multi-column. 768–1023px: rail stays 72px icon-only; panels reduce columns. <768px: rail becomes a fixed bottom tab bar (5 primary items: Dashboard, Commodities, Ask, Brief, Alerts); panels stack single-column.

## States (global)
Loading: skeleton blocks in `--line` at 40% opacity. Empty: centered small `--ink-mute` message + one relevant action. Error: inline `--risk` text "Couldn't load {thing}. Retry." with a retry control — never a raw stack trace.

## Non-goals for Prompt 0
No screen content. No charts. No data rendering beyond the freshness pill. Do NOT invent additional colors, fonts, gradients, or produce illustrations. Do NOT add a top horizontal nav (rail only).

---

# PROMPT 1 — Pulse (front page)

**Purpose:** the daily-open screen. Answers "what should I watch, and what should I do about it?" at a glance. Serves the buyer story: *see what's margin-at-risk before the squeeze lands.* Inherit all Prompt 0 tokens/frame. The **persistent alert rail** (from Prompt 0) is visible on the right of this screen; do not rebuild alerts as a main-column feed — the main column is the *narrative*, the rail is the *inbox*.

## Layout
Main content column (≈8/12) + the Prompt 0 alert rail on the right. Main column, top to bottom:
- **A. Today's Brief** (full width band).
- **B. Ranked stories** (the top 3 things that need action).
- **C. On plan** (collapsed list of calm commodities).
- **D. `<PulseLine>` divider.**
- **E. Data Insights** grid (staged intelligence cards).

## Components

### A. Today's Brief
Band with `--paper-panel`, 1px `--line`, `--r-md`, 24px padding. `<DataLayerLabel>` = "pulse_briefs · authored at seed".
- Eyebrow "TODAY'S BRIEF". Headline (H2 Newsreader) = `pulse_briefs[0].summary` first sentence, or a composed line naming the sharpest movers.
- Body: compose from the brief's `down_movers` — "**{name}** {short cause}. **{name}** {short cause}." then the literal closing clause "Everything else is on plan." (Body 15/24).
- Footer meta (Data-inline): "{count commodities} TRACKED · {count open margin_at_risk alerts} NEED ACTION · AUTHORED AT SEED".

### B. Ranked stories (top 3)
The core of the page — replaces a flat alert list. Data: `alerts` where `status!=='resolved'`, **sorted by `rank_score` desc** (pre-computed = severity × margin-impact × recency), take 3.
Each story is a clickable card (`--paper-panel`, 1px `--line`, `--r-md`, 16px padding, hover `#FBF8F0`, cursor pointer):
- Left: a large rank numeral "1/2/3" (Newsreader 30, `--ink-mute`).
- Right column:
  - Meta row: severity pill (high `--risk`/`--risk-wash`, medium `--watch`/`--watch-wash`, low `--ink-mute`/`--line`, text = severity uppercase Eyebrow) + commodity name (Body 500) + a numbers chip (Data-inline, e.g. margin_pct + margin_impact_cad as "$X impact").
  - Headline (H3) = the alert `message`.
  - **Action line** (Body): lead-in + a **bold action verb** + tail, e.g. "Lock a backup grower this week." — derive the verb from the alert type (margin_at_risk → "Re-price or lock supply"; price_spike → "Pre-buy or substitute"; yield_drop → "Check incoming quality"; quality → "Hold and inspect"; staleness → "Wait for next sync"). This tells the buyer what to *do*.
- Click → Commodity Detail for that `commodity_id`.
- Empty: "Nothing needs action right now. All commodities on plan."

### C. On plan (calm collapse)
A single toggle button (`--paper-panel`, 1px `--line`, `--r-md`, hover `#FBF8F0`): dot + "On plan · {N} commodities" + caret. `N` = commodities with **no** open alert. Collapsed by default. Expanded: a quiet list — each row = dot + commodity name (Body) + a one-line note (Data-inline `--ink-mute`, e.g. latest margin_pct "margin 22.4% · stable"). Rows click → Commodity Detail. This keeps calm items out of the way but reachable.

### E. Data Insights grid
Section label "DATA INSIGHTS" + `<DataLayerLabel>` "staged values · agent references, never plots". A responsive grid (3-up ≥1024px, 2-up 768–1023, 1-up below) of small insight cards. Each card: `--paper-panel`, 1px `--line`, `--r-md`, 16px padding, a title + its own `<DataLayerLabel>`, a tiny viz, and a one-line readout. Build these six:
1. **Price forecast** (label `market_price` / `forecasts`): a commodity name + "+11% next 14 days · today" style readout from `forecasts` (metric price) — pick the largest predicted % move. Tiny up-sparkline `--gold`.
2. **Imports by origin** (label `trade_flow`): top-3 origin countries by `trade_flows.volume_kg` for a chosen commodity (mango), each a mini bar + tonnage; footer "{total} · {YoY} · {month}".
3. **Margin vs target** (label `margin_forecast`): 6 commodities from latest `margin_snapshots`, each a name + a 2-segment bar (actual vs a target marker) + margin_pct. Sort desc.
4. **Yield forecast** (label `ml_forecast`): a commodity + "−6.5 pts expected · advisory band · today" from `forecasts` (metric yield). Tiny down-area `--risk` at 14% opacity.
5. **Forecast accuracy / model trust** (label `validation`): a ring or big number = `forecast_accuracy.accuracy_pct` (e.g. "84%") + "model trust · pred vs actual · 8 cycles" + "updated today". This is the trust card — make it feel authoritative but quiet.
6. **Sourcing calendar** (label `sourcing map`): a 12-cell J–F–M…–D strip for a chosen commodity from `commodities.sourcing_calendar`, each cell tinted by origin, `handoff:true` cells marked; legend lists the origins + "handoff". Shows who supplies when.

## Interactions
- Ranked story card / on-plan row / any commodity name → Commodity Detail.
- On-plan toggle expands/collapses.
- Alert rail buttons (Prompt 0) → Ask pre-filled with `ask_seed`.
- Insight cards are read-only (no drill in v1).

## Visual/viz specs
Bars: horizontal, `--gold` fill on `--gold-wash` track, 6px, `--r-sm`; target markers a 2px `--ink` tick. Sparklines 1.5px, no axes. The ring in card 5: 6px stroke, `--gold` progress on `--line` track, number in IBM Plex Mono centered. No pie charts, no 3D. Only motion on the page is the header pulse sweep.

## Copy (verbatim)
Page title "Pulse". Brief closing clause "Everything else is on plan." On-plan label "On plan · {N} commodities". Ranked empty "Nothing needs action right now. All commodities on plan." Insights label "staged values · agent references, never plots".

## States & edges
Loading: skeleton the brief band + three story cards. Long commodity names: ellipsis one line, full on hover. Zero open alerts: the ranked section shows its calm empty state and every commodity appears under On plan. <1280px: alert rail hides; add a compact "Active alerts ({n}) →" link under the brief that routes to Ask.

## Non-goals
No calendar/date-picker (week fixed to latest). No user-configurable widgets. No export here (that's the Brief). No full map here (that's Commodity Detail). Do not compute effective cost, margin, or rank in the component — read `effective_cost_cad`, `margin_pct`, `rank_score`. Do not rebuild the alert inbox in the main column — it lives in the rail.

---

# PROMPT 2 — Commodity Detail

**Purpose:** the deep single-commodity view — the showpiece that proves cross-entity resolution. Serves buyer stories: *effective cost not just raw price; 90-day trend with spike; where it's sourced + weather.* Inherit Prompt 0.

Route: opened with a `commodity_id` (e.g. `com_broccoli`). Default to `com_broccoli` if none supplied.

## Layout
- **Header block** (full width): back link; commodity name (H1) + severity pill; family + freshness summary; **cross-link buttons** "Ask about this" / "Receiving check" / "Diagnose". Right-aligned: `<PulseLine>` + "Effective cost" hero number.
- **Row 1 — Stock on hand** (full width): the sharpest operational panel.
- **Row 2**: left 7 cols = **Price trend chart**; right 5 cols = **Effective-cost / Yield watch** card.
- **Row 3**: left 5 cols = **Origin map**; right 7 cols = **Science profile** panel.
- **Row 4**: left 7 cols = **Inbound loads**; right 5 cols = **Margin & risk** (with forecast-accuracy trust strip).
- **Row 5**: `<PulseLine>` divider.
- **Row 6**: three equal panels — **Related alerts**, **Quality issues**, **From the Wire / Learn**.
The Prompt 0 alert rail is also visible on this screen.

## Components

### Header block
- Back link "← Back to Pulse" (Small, hover `--ink`). Name from `commodities.name` (H1) + a severity pill reflecting the commodity's highest open alert severity (or "ON PLAN" `--good` if none). Sub-line: `family` + " · " + a freshness summary (e.g. "stock fresh · market 1d"). Cross-link buttons (ghost, 1px `--line-strong`, hover `--gold` border): "Ask about this" → Ask pre-filled "Tell me about {name}"; "Receiving check" → Receiving for this commodity; "Diagnose" → Diagnose.
- Hero: from latest `margin_snapshots` — "EFFECTIVE COST" eyebrow, "$X.XX / unit" (Metric-lg), sub "raw $Y.YY ÷ Z% yield" (Data-inline). The signature analytical lens — prominent.

### Stock on hand (full width) — NEW, sharpest data
`<DataLayerLabel>` = "operational · D365 / ERP". Header "STOCK ON HAND" + "as of {latest inventory.date}". From `inventory` for this commodity (7 daily snapshots).
- If latest `inventory.stale===true`: a `--watch-wash` strip "**May have moved.** {stale_note}" above the metrics.
- Four metric tiles: **On hand** (`on_hand_units` + unit, sub = "{period} · {trend delta vs oldest snapshot}"), **Consumed** (`consumed_units` "this period"), **Produced** (`produced_units` "this period"), **Yield on stock** (`yield_on_stock_pct`, sub "vs {historical_yield_pct} hist", colored `--risk` if below historical by >4 pts). Yield-on-stock is the live compound-loss read.
- **Stock trend** mini-viz: a 7-snapshot dual-line (consumed vs produced) or a small bar strip, `--gold`/`--ink-mute`, caption "STOCK TREND · 7 SNAPSHOTS".

### Price trend chart (7 cols)
`<DataLayerLabel>` = "market_price". Line chart of `price_records`, x = date (90d), y = price_cad. Line `--gold` 2px; area `--gold-wash` 30%. Axes hairline `--line`; ticks IBM Plex Mono 11px `--ink-mute`; horizontal gridlines `--line` 40%.
- **Spike markers**: local maxima >20% above trailing 7-day mean → `--risk` dot + tooltip.
- Origin toggle chips ( commodity's `origin_ids` + "All", default All) re-filter `price_records` by `origin_id`.
- Hover tooltip: date + "$price_cad / unit" + origin, `--dark` box, `#E8E2D4` text.
- Empty: "No price records for this commodity."

### Effective-cost / Yield watch card (5 cols)
`<DataLayerLabel>` = "internal_cost · internal_yield". From `internal_cost` + `internal_yield` + `margin_snapshots` (latest 8 weeks).
- Three stacked metric rows showing the division: "Raw price" (`market_rate_cad`) ÷ "Yield" (`yield_pct`) = "**Effective cost**" (`effective_cost_cad`, emphasized `--gold`).
- Mini sparkline of `effective_cost_cad` over 8 weeks (`--gold-bright`, 1.5px).
- Callout: latest `margin_delta_wow_pts < -3` OR `margin_pct < 14` → `--risk-wash` "Margin under pressure — {matching alert message}"; else `--good-wash` "Margin stable."
- Footer (Small `--ink-mute`): "Effective cost = raw price ÷ yield. A low yield amplifies every price move."

### Origin map (5 cols) — UPGRADED
`<DataLayerLabel>` = "geo_origin + trade_flow · sized by volume". Coordinate plot (NOT live tiles), fixed North-America bounding box lat 18–52, lon -125 to -79. Optional very-light decorative landmass shapes at low opacity (`--line`), non-interactive.
- **Origin markers**: `--gold` dots **sized by trade volume** (join this commodity's origins to `trade_flows.volume_kg`; radius scales with volume). Anomaly ring `--risk` if that origin has `weather_signals.anomaly_flag===true` in the last 3 days. Label = origin name (Small).
- **Facility marker**: plot `facility` (Golden Yield DC) as a distinct square/diamond in `--ink`, labeled "Golden Yield DC".
- **Inbound arc**: for each active `inbound_loads` row (status ≠ arrived), draw a **dashed** `--gold` arc from that load's `origin_id` to the facility. Dashed = active inbound load.
- Legend: origin dot "region · {vol}", `--ink` marker "your DC", "dashed = active inbound load".
- Hover an origin: popover with region, country, typical_season, latest temp_high_c/precip_mm.
- Empty: "No origins mapped."

### Science profile panel (7 cols)
`<DataLayerLabel>` = "library_note · retrieved (RAG), not re-synthesized". From `science_profiles`. Collapsible accordion, all open by default:
- "Postharvest physiology" → postharvest_physiology + respiration_rate + chilling_threshold (Data-inline numbers).
- "Defect mechanisms" → defect_mechanisms.
- "Weather → quality" → weather_quality_chain.
- "Phenology & sourcing" → phenology + sourcing_calendar (prose).
- A "DEFECTS THAT MATTER" chip row (pull 3 defect names from defect_mechanisms) + a "Open full Library note →" link (visual only — represents the Obsidian vault note).
- Footer: source_ref (Small `--ink-mute`). Empty: "Science profile not yet available for this commodity."

### Inbound loads (7 cols) — NEW
`<DataLayerLabel>` = "inbound_load · load weather". From `inbound_loads` for this commodity. If none: "No inbound loads in transit." Each load card:
- Row: origin name (Body 500) + status pill (`in transit`/`at border`/`arriving today`/`arrived` — `--watch-wash` for at-border, `--good-wash` for arriving/arrived).
- Three tiles: **Qty** (`qty` + unit), **ETA** (`eta_date`), **Lot** (`lot_code`).
- A `--paper` strip with the `weather_note` (Body `--ink-soft`) — the load already "knows" what it went through.

### Margin & risk (5 cols) — NEW (merges margin + trust + alerts)
`<DataLayerLabel>` = "margin_forecast · alerts · forecast accuracy".
- Top: latest `margin_pct` + "vs target" (compute against a 20% reference marker), a 2-segment bar (actual vs marker).
- **Forecast-accuracy trust strip**: "Forecast accuracy {forecast_accuracy.accuracy_pct}%" + a thin bar + "{note} · how much to trust the forward numbers". This is the trust signal.
- "ACTIVE ALERTS" list: this commodity's open `alerts` (tag + age + message, 2-line). Empty: "No open alerts."

### Related alerts / Quality issues / Wire+Learn (3 panels)
- **Related alerts**: `alerts` where commodity_id matches, `status!=='resolved'` (tag + type + 2-line message). Empty: "No open alerts."
- **Quality issues** (`<DataLayerLabel>` "powerapps_qa"): `quality_issues` for this commodity, latest 6 by date — date + issue_type + severity chip + qty_affected_units. Empty: "No quality issues logged."
- **From the Wire / Learn**: `wire_items` + `learn_cards` for this commodity (merge, cap 4). Wire → lane chip + headline (→ Wire). Learn → `graduation-cap` + title (opens card modal). Empty: "Nothing filed for this commodity yet."

## Interactions
Cross-link buttons route to Ask/Receiving/Diagnose (carry `commodity_id`). Origin toggle filters chart. Chart tooltip. Map origin hover popover. Accordion expand/collapse. Alert/wire/learn items link out. Back link → Pulse.

## Copy (verbatim)
Effective-cost footer: "Effective cost = raw price ÷ yield. A low yield amplifies every price move." Stock stale strip: "May have moved." Inbound empty "No inbound loads in transit." Other empty states as specified.

## States & edges
Loading: skeleton header hero + stock tiles + chart. Missing science profile / no loads / no quality: each panel shows its own empty state, others keep working. Stale stock: show the `--watch-wash` strip and keep the numbers visible. Long name: wrap to two lines in H1. One origin: map renders one dot + DC.

## Non-goals
No live/tiled map (coordinate plot only). No editing of science or stock content. No forecast *chart* here (accuracy strip + Pulse cards cover forecasts). Do not recompute effective cost, yield-on-stock, or margin — display the pre-computed fields.


---

# PROMPT 3 — Ask / Agent

**Purpose:** plain-language query surface over the whole hub — the core product value. Serves: *ask "why is broccoli margin down?" and get the cause without digging.* Inherit Prompt 0.

## Layout
Two-region: **left 8 cols** conversation column (centered, max 720px); **right 4 cols** "Suggested questions" + "Recent" sidebar. On <900px the sidebar collapses under the conversation.

## Components

### Conversation column
- **Provenance legend** (pinned at top of the column): the four `<ProvChip>` classes in a row — "hard-signal · pre-computed · science · inference" — with a small "PROVENANCE" Eyebrow label. This is the key to reading every answer.
- Empty/first state: centered — H2 "Ask Produce Pulse", Body `--ink-soft` "Ask anything about your commodities — margins, science, sourcing, quality. Answers are grounded in your data.", and a grid of 4 example question chips drawn from `canonical_queries` (pick q01, q02, q05, q08).
- Message input pinned bottom of column: multiline textarea (`--paper-panel`, 1px `--line-strong`, `--r-md`, placeholder "Ask about a commodity, margin, or market…"), a send button (`--gold` bg, `--ink` text, `arrow-up` icon), and a small `--ink-mute` note "Demo answers are illustrative."
- On submit: append a **user bubble** (right-aligned, `--gold-wash` bg, `--r-md`) then an **agent answer block** (left-aligned, `--paper-panel`, 1px `--line`) with a "PRODUCE PULSE · synthesis" label at its head.
- If arriving from an alert or cross-link, the input is **pre-filled** with the `ask_seed` / "Tell me about {name}" text and auto-submitted.

### Agent answer block (mocked, keyed to canonical_queries)
Match the submitted text (case-insensitive contains) against `canonical_queries.question`. If matched, render a structured mock answer with four typed regions:
- **Synthesis prose** (Body): 2–4 sentences. E.g. for q02 "Why is broccoli margin down?": pull latest `margin_snapshots`/`internal_cost`/`internal_yield` for com_broccoli and state the effective-cost squeeze in words. This region is the `inference` class.
- **Data readout** (staged values): a small tile row (label / value / sub) pulled from the query's `data_layers` — e.g. effective cost, yield, margin. Each tile carries a `<ProvChip>` typed **hard-signal** (raw price/weather/trade) or **pre-computed** (margin/effective cost/forecast). Optional inline mini-viz: margin/price → sparkline; sourcing → 2-line origin+weather; science → a `science`-typed excerpt.
- **Provenance chips**: one `<ProvChip>` per file in `data_layers`, each typed by its provenance class (see dictionary) — this shows *what kind of evidence* the answer stands on, not just which file.
- **Freshness line** (Data-inline `--ink-mute`): "answered from pre-computed data · updated {relative} · ~$0.01".
If no match: render "This is a demo — I can answer the suggested questions with your data. Try one from the right." (do NOT fabricate a data answer for unmatched input).

### Sidebar (right 4 cols)
- "SUGGESTED QUESTIONS" (Eyebrow) → list ~8 from `canonical_queries` grouped by intent_type (briefing, diagnosis, margin, science, sourcing, market). Click populates + submits the input.
- "RECENT" (Eyebrow) → last 6 from `query_log` (question + relative date + cost_cad). Click re-runs.

## Interactions
Submit via button or Cmd/Ctrl+Enter. Example/suggested/recent chips populate and submit. Evidence chips show source tooltip. Auto-scroll to newest message. New-conversation control (broom/`plus` icon) clears the column back to empty state.

## Copy (verbatim)
Empty headline "Ask Produce Pulse". Empty sub "Ask anything about your commodities — margins, science, sourcing, quality. Answers are grounded in your data." Unmatched "This is a demo — I can answer the suggested questions with your data. Try one from the right." Input note "Demo answers are illustrative."

## States & edges
Loading (between submit and answer): a 3-dot typing indicator in an agent bubble for ~600ms. Long answers: block scrolls with the column, no truncation. Empty query submit: ignored. Duplicate question: still answers.

## Non-goals
No real API calls. No streaming. No file upload / vision in v1 mockup. No free-text answers for unmatched questions (keep it honest — demo scope). Do not invent numbers not present in the data.

---

# PROMPT 4 — Weekly Pulse Brief

**Purpose:** the rendered executive report. Serves the exec story: *one-screen weekly brief, grasp margin movement in two minutes.* Inherit Prompt 0. This screen should feel like a polished document, not a dashboard — lean into the Newsreader serif and generous whitespace.

## Layout
Single centered column, max-width 820px, document-style. Top masthead, then dated sections.

## Components

### Masthead
- Logo mark + wordmark, centered. Beneath: "WEEKLY PULSE BRIEF" (Eyebrow, letter-spaced). "Week of Jun 29, 2026" (Data-inline). A full-width `<PulseLine>` divider under the masthead. Right of masthead: an "Export" ghost button (`download` icon, visual only) + "Share" (`share-2`, visual only).
Data source: `pulse_briefs` (single record, id `brief_2026w26`).

### Summary
- H2 "This week" + the `summary` paragraph in Body 15/24 (slightly larger reading size). Generous 24px margins.

### Down movers (section)
- H2 "Margins under pressure". For each item in `down_movers`: a bordered block (`--risk` 3px left border, `--paper-panel`): headline (H3), body (Body `--ink-soft`), and a metric row (Data-inline chips): margin_pct, effective_cost, yield_pct, delta (red ▼). Commodity headline links to Commodity Detail.

### Up movers (section)
- H2 "Margins improving". Same block pattern with `--good` left border and green ▲ deltas. From `up_movers`.

### Referenced alerts (section)
- H2 "Flagged this week". List the alerts whose ids are in `alerts_referenced` (join to `alerts`): severity pill + commodity + message. Each links to Alerts screen.

### Freshness footer
- `<PulseLine>` divider, then the `freshness` string in Small `--ink-mute`, and "Generated Jun 29, 2026 · Produce Pulse" (Data-inline).

## Interactions
Export/Share are visual-only (on click, toast "Export coming soon"). Commodity headlines → Commodity Detail. Alert rows → Alerts. Otherwise read-only.

## Visual/viz specs
No charts on the brief — it's prose + metric chips by design. Metric chips: `--paper-panel`, 1px `--line`, `--r-sm`, IBM Plex Mono value + Eyebrow label. Section headings in Newsreader carry the document feel. Keep line length comfortable (~70 chars).

## Copy (verbatim)
Masthead label "WEEKLY PULSE BRIEF". Section titles exactly: "This week", "Margins under pressure", "Margins improving", "Flagged this week". Footer suffix "· Produce Pulse". Export toast "Export coming soon".

## States & edges
Loading: skeleton masthead + summary lines. If a movers array is empty: hide that section entirely (don't show an empty block). Print: should read cleanly if printed (document layout already supports it).

## Non-goals
No interactive charts, no filters, no editing. No date navigation (single latest brief). Do not duplicate the Dashboard — this is the narrative report, not the live console.

---

# PROMPT 5 — Sources / Ingestion Health

**Purpose:** the data-hub surface — proves this is a platform, not an app. Serves the developer/ops story: *is any source behind on syncing?* Inherit Prompt 0.

## Layout
- **Row A**: full-width summary strip — counts by status.
- **Row B**: full-width **Sources table**.
- **Row C**: `<PulseLine>` divider.
- **Row D**: **Ingestion run log** (full width), filterable by source.

## Components

### Summary strip
Three cards: "SOURCES GREEN" (count status green / total), "SOURCES SYNCING" (amber count, `--watch`), "FAILED RUNS (14d)" (count `ingestion_runs.status==='failed'`, `--risk` if >0). Metric-lg values.

### Sources table
From `sources` (6 rows). Columns: Source name (Body 500), Type (chip — market_price/trade_flow/weather/internal_erp/internal_powerapps mapped to friendly labels: "Market price", "Trade flow", "Weather", "ERP (internal)", "PowerApps QA"), Cadence (Data-inline), Status (dot + label green/amber/red), Last sync (Data-inline date), Records (Data-inline, thousands-separated). Amber/red rows tinted. Row click → filters the run log below to that source.

### Ingestion run log
From `ingestion_runs`. Filter chips: [All sources | one per source name] (default All). Columns: Timestamp (Data-inline), Source, Status (success `--good` / failed `--risk` pill), Rows ingested (Data-inline), Duration (Data-inline, "Xms"), Error (Body `--risk` when present, else "—"). Sort newest first. Failed rows get `--risk-wash` tint.
Empty (filtered): "No runs recorded for this source in the window."

## Interactions
Click a source row → set run-log filter to that source. Filter chips switch the log. No editing (read-only monitoring in mockup).

## Visual/viz specs
Status dots: 8px circle, green/amber/red. Tables: hairline row separators `--line`, header row Eyebrow labels, hover row `--gold-wash`. No charts required; optionally a tiny 14-day success/fail bar strip per source (green/red ticks) if trivial.

## Copy (verbatim)
Page title "Sources". Empty log "No runs recorded for this source in the window." Type labels as mapped above.

## States & edges
Loading: skeleton table rows. A source with zero runs: show it in the table, empty log on filter. Long error text: wrap to two lines.

## Non-goals
No connector configuration / credentials UI (out of scope). No manual "sync now" action in mockup (or make it visual-only with a toast). Do not expose internal record contents here — this screen is about pipeline health, not data browsing.

---

# PROMPT 6 — The Wire

**Purpose:** operational produce news in three lanes. Serves: *skim the Wire by lane to catch market/logistics changes.* Inherit Prompt 0.

## Layout
- **Header**: title + lane filter chips [All | Market | Produce | Logistics] (default All).
- **Standing feature** (full width, pinned top): the mango `is_standing===true` item, styled as a featured card.
- **Feed**: responsive three-column masonry on ≥1024px (one column per lane visually grouped), single column stacked below. Each item is a card.

## Components

### Lane filter
Chips mapped to `wire_items.lane`: market/produce/logistics. Lane colors: Market `--gold`, Produce `--good`, Logistics `--ink-soft` — used as a 3px top border on each card and as the lane chip color.

### Standing feature card
The `is_standing` item (mango). Larger card, `--gold` top border, "STANDING FEATURE" eyebrow tag, headline (H3), body (Body), source + published_date (Data-inline). Links to Commodity Detail for com_mango. Persists regardless of lane filter (with a subtle note if filtered out of its lane).

### Wire item card
From `wire_items`, sorted by published_date desc. Each card (`--paper-panel`, 1px `--line`, `--r-md`, lane-colored 3px top border, 16px padding): lane chip (Eyebrow, lane color), headline (H3), body (Body `--ink-soft`), footer row — source (Data-inline `--ink-mute`) + published_date + if `commodity_id` present a "sprout" icon linking to that Commodity Detail.
Empty (filtered): "No items in this lane right now."

## Interactions
Lane chips filter the feed (standing feature stays pinned). Commodity link → Commodity Detail. Card click (if commodity-linked) → detail; otherwise no navigation.

## Visual/viz specs
No imagery (brand rule). Lane color is the only chromatic differentiator between cards. Masonry/columns should not reorder jarringly on filter — animate opacity/height gently, respect reduced-motion.

## Copy (verbatim)
Page title "The Wire". Standing tag "STANDING FEATURE". Empty lane "No items in this lane right now."

## States & edges
Loading: skeleton 6 cards. Long headlines: wrap, don't truncate (news needs the full line). If somehow no standing item: hide the feature slot.

## Non-goals
No comments, no external article fetching, no images. No infinite scroll (finite mock feed). Do not merge lanes into one undifferentiated list — the three-lane structure is the point.

---

# PROMPT 7 — Desk Notes

**Purpose:** the central operational-issues log where buyers/ops record problems and the agent participates. Serves: *running log of receiving/quality issues; agent weighs in on a live issue.* Inherit Prompt 0.

## Layout
Master–detail. **Left 5 cols**: notes list + "New note" button + tag/status filters. **Right 7 cols**: selected note detail with threaded discussion. On <900px, list and detail become two stacked views with a back control.

## Components

### List column
- Top: "New note" button (`--gold` bg, `plus` icon) + filters: tag chips [All | Short | Load | Delay | Quality | General] (map to `issue_notes.tag`) and a status toggle [Open | Resolved | All] (default Open).
- List of `issue_notes` (sort: open first, then created_date desc). Each list item: tag chip (colored — short `--watch`, load `--gold`, delay `--risk`, quality `--risk`, general `--ink-soft`), title (Body 500), commodity name (Data-inline `--ink-mute`), created_date, status dot (open `--watch` / resolved `--good`). Selected item highlighted `--gold-wash`.
- Empty: "No notes match these filters."

### Detail column (selected note)
- Header: title (H2), tag chip, linked commodity name (→ Commodity Detail), status pill, created_date; a "Resolve"/"Reopen" toggle button (`--good` when resolving).
- Body: the note `body` (Body).
- **Thread**: render `thread[]` as a conversation. `role==='user'` → left, `--paper-panel`, avatar initial. `role==='agent'` → left with a distinct `--gold-wash` background + `<PulseLine>` mini-mark to signal the agent, label "Produce Pulse" (Eyebrow). Each entry shows message (Body) + timestamp (Data-inline `--ink-mute`).
- Reply composer at bottom: textarea + "Add reply" (`--gold`) and an "Ask the agent" ghost button (`message-circle` icon). Both visual-only: "Add reply" appends a user entry locally; "Ask the agent" appends a canned agent entry ("Looking at the data for {commodity}…") — clearly demo.
- If resolved: show resolved_date and a `--good-wash` "Resolved" banner.

## Interactions
Select a note → load detail. New note button → open a modal (fields: title, tag select, commodity select from `commodities`, body) that on save appends locally to the list (mockup only). Resolve/Reopen toggles status locally. Reply/Ask-agent append locally. Commodity link → detail.

## Visual/viz specs
Tag colors as specified. Agent messages must be visually distinct (gold wash + pulse mark) so the human/agent distinction is instant. No imagery.

## Copy (verbatim)
Page title "Desk Notes". New button "New note". Composer buttons "Add reply" / "Ask the agent". Canned agent reply "Looking at the data for {commodity}…". List empty "No notes match these filters."

## States & edges
Loading: skeleton list + empty detail placeholder ("Select a note to view the thread."). No note selected: show that placeholder. New-note modal validation: title + tag required. Long threads: detail column scrolls.

## Non-goals
No real agent call (canned reply only). No file attachments. No @mentions or notifications. No delete (resolve is the terminal state). Keep the modal minimal — this is issue capture, not a ticketing system.

---

# PROMPT 8 — Receiving Check

**Purpose:** the QA/receiving front door. Pick an inbound commodity → get inspection guidance fused from current origin weather + the science defect atlas. Serves the ops story: *inspection guidance grounded in science, fast, at receiving.* Inherit Prompt 0. (This is the operational surface that eventually binds to the PowerApps QA module.)

## Layout
Single column, max 900px. Top: intro line + a row of inbound-commodity picker chips. Below: the **guidance panel** for the selected commodity.

## Components

### Commodity picker
Intro (Body `--ink-soft`): "Pick an inbound commodity to get inspection guidance fused with current origin weather and the defect atlas." Chips: one per commodity that has an active `inbound_loads` row (fallback: all commodities). Chip = commodity name + " · " + its inbound origin (Data-inline). Default-select the first (broccoli). Selected chip `--gold-wash`.

### Guidance panel (for the selected commodity)
`key` on commodity so it re-renders on change. Composed from `inbound_loads` (origin + weather_note) + `science_profiles` (defect_mechanisms, postharvest_physiology, chilling_threshold) + latest `weather_signals` for the origin.
- **Origin signal strip** (`--paper-panel`, `--watch-wash` if the origin has a recent anomaly): "**Origin signal · {origin}** — {weather summary from weather_signals + inbound_loads.weather_note}".
- **INSPECT NOW** section (Eyebrow). A checklist of 3 specific defects to look for, derived from the commodity's `defect_mechanisms` (split into named checks). Each row: an `atlas` tag chip (`science` `<ProvChip>`), the defect name (Body 500) + a severity/likelihood tag, and a one-line "what to look for" description. This is the actionable core.
- **HOLD GUIDANCE** block: from `postharvest_physiology` + `chilling_threshold` + climacteric flag — e.g. "Climacteric + chill-sensitive: run first, don't hold below {chilling_threshold}." (Body).
- **SOURCES** row: `<ProvChip>` provenance for the inputs — "weather_signals" (hard-signal), "science_profiles" (science), "inbound_loads" (hard-signal).

## Interactions
Picker chips switch the guidance panel. A "Diagnose a photo instead →" link routes to Diagnose carrying the commodity. Read-only otherwise (no logging in mockup — note where the PowerApps write would go).

## Copy (verbatim)
Page title "Receiving Check". Intro exactly as above. Section labels "INSPECT NOW", "HOLD GUIDANCE", "SOURCES". Cross-link "Diagnose a photo instead →".

## States & edges
Loading: skeleton picker + panel. Commodity with no science profile: show "Defect atlas not yet available — general receiving checks only." and still show the origin signal. No anomaly: origin strip stays neutral (`--paper-panel`), not alarmist.

## Non-goals
No photo upload here (that's Diagnose). No writing an inspection record (mockup) — but leave an obvious "Log result" affordance as visual-only, tagged for the future PowerApps bind. No editing the defect atlas.

---

# PROMPT 9 — Diagnose (from a photo)

**Purpose:** the one justified live-agent/vision surface. Upload or sample a produce photo → match against the defect atlas → mechanism (science) + context (origin + lot history) + rule-out. Serves: *tell me normal vs anomalous, fast, with a reason.* Inherit Prompt 0.

## Layout
Single column, max 820px. State machine: **empty** (no image) → **busy** (matching) → **done** (result).

## Components

### Empty state
Centered. Icon (`scan-search`). H2 "Diagnose a defect from a photo". Body `--ink-soft`: "Upload a produce image. The agent matches it against the defect atlas, then enriches with current origin weather and recent lot history to tell you *normal* vs *anomalous*." Two controls: a file input labeled "Upload image" (accept image/*) and a ghost button "Try a sample — broccoli crown" (hover `--gold` border). A small `--ink-mute` note: "Vision runs live — this is the one place the agent looks, not just reads."

### Busy state (≈1.2s after image chosen)
A spinner (respect reduced-motion → static) + a two-line status: "Matching against defect atlas…" / "vision → defect_image → market_intel" (Data-inline). Shows the pipeline honestly.

### Done state (result card)
Show the chosen image (sample thumbnail or uploaded) + a "↺ New image" reset. Then the result (`--paper-panel`, 1px `--line`):
- **Verdict row**: verdict text (e.g. "Likely normal maturity browning" / "Anomalous — chilling injury") + "{confidence}% match" (Data-inline). Verdict tone: `--good` if normal, `--watch`/`--risk` if anomalous.
- Matched defect name (H3) + a thin confidence bar.
- **MECHANISM · science** (Eyebrow + `science` `<ProvChip>`): a paragraph from the matched commodity's `science_profiles.defect_mechanisms`.
- **CONTEXT · current origin + history** block (`--paper-panel`): fuse latest `weather_signals` for the origin + recent `quality_issues` for the commodity — "Origin ran {x}; you've logged {n} similar flags this month — this reads as {normal/anomalous}."
- **RULE OUT** block: one line on what else it could be and how to tell (derived from a second plausible defect).
- **Provenance** row: `<ProvChip>`s — "vision" (inference), "science_profiles" (science), "weather_signals" (hard-signal), "quality_issues" (hard-signal).

For the mockup, key the sample ("broccoli crown") to a fixed convincing result; an uploaded image also routes to the same sample result (label it "demo match").

## Interactions
File input or sample → busy → done. "↺ New image" resets to empty. A "See receiving checks →" link routes to Receiving for the matched commodity.

## Copy (verbatim)
Page title "Diagnose". Empty headline "Diagnose a defect from a photo". Sample button "Try a sample — broccoli crown". Busy lines "Matching against defect atlas…" / "vision → defect_image → market_intel". Section labels "MECHANISM · science", "CONTEXT · current origin + history", "RULE OUT". Reset "↺ New image".

## States & edges
No image: empty state. Upload of a non-image: ignore with inline note "Please choose an image file." Busy: block the controls. Done: everything scrolls. Make clear (a small tag) when the result is the demo/sample match rather than a real inference.

## Non-goals
No real model call in the mockup (canned sample result). No image storage/gallery. No batch diagnosis. Do not overclaim confidence — always pair the verdict with the rule-out.

---

# PROMPT 10 — Sales

**Purpose:** the commercial view — pricing by commodity + sell-through, so buying decisions see the demand side. Serves: *what's the sell-through on cucumber this month; where are prices landing.* Inherit Prompt 0.

## Layout
- **Row A — KPI band** (full width): four stat cards.
- **Row B — Pricing by commodity** (full width table/list).
- **Row C — Sales orders** (full width table).

## Components

### KPI band (4 cards)
`<DataLayerLabel>` on the band "sales_orders · margin_snapshots". Eyebrow + Metric-lg + Small sub.
1. "REVENUE · 90D" — sum `sales_orders.revenue_cad`. Sub: "N orders".
2. "TOP COMMODITY" — commodity with highest summed revenue. Sub: "$X".
3. "AVG MARGIN" — mean latest `margin_snapshots.margin_pct`. Sub: WoW arrow.
4. "ACTIVE CUSTOMERS" — distinct `sales_orders.customer` count. Sub: top customer name.

### Pricing by commodity
Header "Pricing by commodity" + `<DataLayerLabel>` "internal_cost · margin_snapshots". A row per commodity (join latest `internal_cost` + `margin_snapshots`): name (Body 500, → Commodity Detail) · contract_rate_cad · market_rate_cad · **effective_cost_cad** (emphasized) · sell_price_cad · margin_pct (colored chip, `--risk` <14%, `--good` ≥20%). Sortable by margin (default) or name. This ties price to the effective-cost lens.

### Sales orders
Header "Recent orders" + a customer filter chip row (distinct customers + "All"). Table from `sales_orders` (latest 40 by date): date · commodity (→ detail) · customer · qty + unit · revenue_cad. Sort newest first. Empty (filtered): "No orders for this customer in the window."

## Interactions
Commodity names → Commodity Detail. Pricing sort toggle. Customer filter on orders. Read-only otherwise.

## Visual/viz specs
Margin chips as elsewhere. Effective-cost column emphasized (`--gold`, IBM Plex Mono). Tables: hairline rows `--line`, Eyebrow headers, hover `--gold-wash`. No charts required (optional tiny revenue sparkline in KPI card 1).

## Copy (verbatim)
Page title "Sales". Section titles "Pricing by commodity", "Recent orders". Orders empty "No orders for this customer in the window."

## States & edges
Loading: skeleton KPI band + table rows. Long customer names: ellipsis. Zero orders: calm empty state.

## Non-goals
No order creation/editing. No forecasting of demand here (Pulse covers forecasts). No customer CRM detail. Do not recompute margin or effective cost — read the pre-computed fields.

---

## Build-order reminder
**NOW (do not add features until these render):** 0 → 1 (Pulse) → 2 (Commodity Detail) → 3 (Ask) → 4 (Pulse Brief).
**NEXT:** 8 (Receiving) → 9 (Diagnose) → 10 (Sales) → 5 (Sources).
**LATER:** 6 (Wire) → 7 (Desk Notes) → Alerts inbox → Learn/Did-You-Know (v1.1).
Receiving and Diagnose are prioritized into NEXT (ahead of Wire/Desk Notes) because they carry the QA-integration and vision use cases that most differentiate the product. Every prompt follows the same spec discipline: exact tokens, exact field bindings, verbatim copy, explicit non-goals.
