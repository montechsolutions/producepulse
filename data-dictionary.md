# Produce Pulse — Data Dictionary

Mock data layer for the CD mockup. Anchor date ("now") = **2026-06-29**. All IDs are stable strings; all cross-references resolve (validated: 0 dangling refs). 27 files, 5,809 rows. Currency is CAD throughout. Dates are ISO `YYYY-MM-DD`.

**Relationship spine:** `commodities` is the hub. Almost every fact/signal/content file references `commodity_id`. `origins` anchors geography and weather. `sources` anchors ingestion. The four locked content artifacts (`pulse_briefs`, `learn_cards`, `wire_items`, `issue_notes`) hang off commodities.

---

## Reference entities

### commodities.json (24)
The master list. Hub root.
| field | type | notes |
|---|---|---|
| id | string | e.g. `com_broccoli` |
| name | string | display name |
| family | string | Leafy Greens / Brassica / Allium / Root / Cucurbit / Solanaceae / Herb / Tropical |
| category | string | Vegetable / Fruit / Herb |
| is_fresh_cut | bool | processing grade |
| default_yield_pct | number | baseline usable yield |
| unit | string | purchase unit (case/lb/sack/etc.) |
| base_price_cad | number | reference price for the unit |
| origin_ids | string[] | → origins.id |
| climacteric | bool | ripens post-harvest |
| science_profile_id | string | → science_profiles.id |
| sourcing_calendar | object[] | 12 entries `{month, origin_id, handoff}` — which origin supplies each month; `handoff:true` marks a transition. Powers the sourcing-calendar strip. |

### origins.json (12)
Growing regions. Powers the origin map.
`id, name, country (USA/MEX/CAN), region, lat, lon, typical_season`

### suppliers.json (10)
`id, name, origin_id (→origins), reliability_score (0–1)`

### facility.json (1)
The processing plant / DC — the point inbound loads converge on. Powers the origin-map facility marker.
`id, name, role, city, lat, lon, note`

### users.json (4)
`id, name, role (admin/buyer/ops/exec), home_view`

---

## Data hub / ingestion

### sources.json (6)
Source registry — the data-hub health surface.
`id, name, type (market_price/trade_flow/weather/internal_erp/internal_powerapps), cadence, status (green/amber/red), connector, last_sync, record_count`

### ingestion_runs.json (84)
Sync log, 14 days × 6 sources.
`id, source_id (→sources), timestamp, status (success/failed), rows_ingested, duration_ms, error`

---

## Fact / signal entities (normalized store)

### price_records.json (2,184)
Daily spot prices, 90-day series per commodity. Built-in spikes on romaine, broccoli, cilantro, honeydew, mango, cauliflower for realistic charts.
`id, commodity_id (→commodities), origin_id (→origins), source_id (→sources), market, date, price_cad, unit`

### weather_signals.json (1,092)
Daily weather, 90-day series per origin.
`id, origin_id (→origins), source_id, date, temp_high_c, temp_low_c, precip_mm, gdd, anomaly_flag`

### trade_flows.json (144)
Monthly cross-border volume/value, 6 months per commodity.
`id, commodity_id, origin_country, dest_country, date, volume_kg, value_cad, source_id`

### sales_orders.json (532)
D365 sales orders across the window.
`id, commodity_id, date, qty, unit, revenue_cad, customer, source_id`

### quality_issues.json (140)
PowerApps QA capture, ~5 months (the real dataset that exists today).
`id, commodity_id, date, issue_type, severity (low/medium/high), qty_affected_units, source_id, note`

### inventory.json (168)
Stock-on-hand snapshots — 7 recent daily snapshots per commodity (D365/ERP). The sharpest operational data. Powers the Stock panel + stock trend.
`id, commodity_id, date, on_hand_units, unit, consumed_units, produced_units, yield_on_stock_pct, historical_yield_pct, stale, stale_note, source_id`
> `yield_on_stock_pct` vs `historical_yield_pct` is the live compound-loss read. Watermelon's latest snapshot carries `stale:true` to exercise the freshness gate.

### inbound_loads.json (21)
In-transit product moving toward the facility (D365). Powers the Inbound Loads panel and the origin-map inbound arc.
`id, commodity_id, origin_id (→origins), facility_id (→facility), status (in transit/at border/arriving today/arrived), qty, unit, eta_date, lot_code, load_temp_c, weather_note, source_id`
> `weather_note` fuses the origin's latest weather anomaly with the commodity's climacteric status into a receiving instruction — the load already "knows" what it went through.

---

## Pre-compute / semantic layer

### internal_yield.json (336)
Weekly expected vs actual yield, 13 weeks per commodity.
`id, commodity_id, week, expected_yield_pct, actual_yield_pct, variance_pts`

### internal_cost.json (336)
Weekly cost with the **key metric**.
`id, commodity_id, week, contract_rate_cad, market_rate_cad, yield_pct, effective_cost_cad`
> **effective_cost_cad = contract_rate_cad ÷ (yield_pct/100)** — the compound-loss lens. This is the single most important computed field in the system.

### margin_snapshots.json (336)
Weekly margin roll-up, 13 weeks per commodity. Powers dashboard movers + pulse brief.
`id, commodity_id, week, raw_price_cad, yield_pct, effective_cost_cad, sell_price_cad, margin_pct, margin_delta_wow_pts`

### forecasts.json (192)
4-week-ahead price & yield forecasts per commodity (Prophet, mock).
`id, commodity_id, metric (price/yield), horizon_date, predicted_value, conf_lower, conf_upper, model`

### forecast_accuracy.json (24)
Model-trust surface — one per commodity. Answers "how much should I trust the forward numbers?"
`id, commodity_id, accuracy_pct, cycles, mape_pts, note`

### alerts.json (24)
Derived alerts. Types: `margin_at_risk`, `price_spike`, `yield_drop`, `quality`, `staleness`.
`id, commodity_id, type, severity (low/medium/high), triggered_date, message, status (open/acknowledged/resolved), forecast_id, margin_impact_cad, rank_score, ask_seed`
> `rank_score` is **pre-computed** as severity × margin-impact × recency — the agent never scores. It drives the ranked-stories order on the Pulse. `ask_seed` is a ready-made question so clicking an alert opens Ask pre-filled.

---

## Knowledge tier (RAG source)

### science_profiles.json (24)
Slow-changing science library, one per commodity (honeydew methodology).
`id, commodity_id, common_name, family, climacteric, taxonomy, phenology, defect_mechanisms, postharvest_physiology, respiration_rate, chilling_threshold, weather_quality_chain, sourcing_calendar, source_ref`

---

## Content artifacts (the 4 locked DB objects)

### pulse_briefs.json (1)
The weekly executive report.
`id, week, generated_date, summary, down_movers[], up_movers[], alerts_referenced[], freshness`
Each mover: `{commodity_id, headline, body, metrics{margin_pct, effective_cost, yield_pct, delta}}`

### learn_cards.json (8)
"Did You Know" cards. Categories: science/market/logistics/ops.
`id, title, body, category, commodity_id (nullable), source_ref`

### wire_items.json (10)
"The Wire" news, 3 lanes. Mango is the standing feature (`is_standing:true`).
`id, lane (market/produce/logistics), headline, body, source, commodity_id (nullable), is_standing, published_date`

### issue_notes.json (5)
"Desk Notes" operational log. Tags: short/load/delay/quality/general. Agent participates in the thread.
`id, title, body, tag, commodity_id, status (open/resolved), created_date, resolved_date (nullable), thread[]`
Each thread entry: `{role (user/agent), message, timestamp}`

---

## Agent / instrumentation

### canonical_queries.json (18)
The query catalog — the acceptance test. Every question maps to the data layers that must answer it.
`id, question, intent_type, data_layers[], example_answer_ref`

### query_log.json (73)
Usage instrumentation sample, 30 days.
`id, timestamp, user, question, intent, cost_cad, used_vision`

---

## Provenance classes (evidence typing)

Every value the agent surfaces carries a **provenance class** so the user knows *what kind of evidence* backs it. This maps 1:1 to the architecture tiers and drives the provenance chips/legend in the UI.

| class | meaning | source files |
|---|---|---|
| **hard-signal** | raw ingested fact, not derived | price_records, weather_signals, trade_flows, sales_orders, quality_issues, inventory, inbound_loads |
| **pre-computed** | deterministic derivation, staged at seed | internal_cost, internal_yield, margin_snapshots, forecasts, forecast_accuracy, alerts |
| **science** | retrieved from the library (RAG), not re-synthesized | science_profiles, learn_cards |
| **inference** | the agent's own synthesis/judgment | pulse_briefs prose, agent answers, desk-note agent replies |

Rule the UI enforces: the agent **references** pre-computed and hard-signal values; it never re-derives or plots them. Only `inference` is the model talking.

## Cross-reference map (who points at whom)

```
commodities ──< price_records >── origins ──< weather_signals
     │                                │
     ├──< margin_snapshots            ├──< suppliers
     ├──< internal_cost / internal_yield
     ├──< forecasts ──< alerts        └──< inbound_loads >── facility
     ├──1 forecast_accuracy
     ├──< inventory (stock snapshots)
     ├──< sales_orders / trade_flows / quality_issues
     ├──1 science_profiles
     ├──< wire_items / learn_cards / issue_notes
     └──< (pulse_briefs.movers[])

sources ──< ingestion_runs
sources ──< (referenced by every fact file via source_id)
canonical_queries ──> (names the files each query must touch)
```
