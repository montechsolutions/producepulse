# Produce Pulse — Data Layer Contract (README)

This is the **swap seam**. Components never import JSON directly and never hardcode data. They call one thin data layer. When real data arrives, you replace the *fetcher* behind each entity — one function per source — and nothing in the UI changes.

## The rule

> Components read data **only** through `dataLayer.get(entity, params)`. No `import x from './data/x.json'` inside a component. Ever.

That single rule is what makes mock → real a per-source edit instead of a rewrite.

## Structure

```
/data/*.json          # mock data (this folder) — the current "backend"
/lib/dataLayer.js     # the ONLY module that knows where data comes from
/lib/schema.js        # entity names + shapes (mirror of the data dictionary)
/components/*         # read via dataLayer.get(...), never touch /data directly
```

## The data layer (contract)

```js
// lib/dataLayer.js  — mock implementation
const cache = {};
async function load(entity) {
  if (!cache[entity]) cache[entity] = await fetch(`/data/${entity}.json`).then(r => r.json());
  return cache[entity];
}

export const dataLayer = {
  // Every screen uses ONLY these verbs. Signatures stay identical after the real swap.
  async get(entity, { where = {}, sort = null, limit = null } = {}) {
    let rows = await load(entity);
    for (const [k, v] of Object.entries(where)) rows = rows.filter(r => r[k] === v);
    if (sort) rows = [...rows].sort((a, b) => (a[sort.key] > b[sort.key] ? 1 : -1) * (sort.dir === 'desc' ? -1 : 1));
    if (limit) rows = rows.slice(0, limit);
    return rows;
  },
  async getOne(entity, id)      { return (await load(entity)).find(r => r.id === id) || null; },
  async related(entity, key, id){ return (await load(entity)).filter(r => r[key] === id); },
};
```

Screens call it like:

```js
const alerts   = await dataLayer.get('alerts', { where: { status: 'open' }, sort: { key: 'severity', dir: 'desc' } });
const broccoli = await dataLayer.getOne('commodities', 'com_broccoli');
const prices   = await dataLayer.related('price_records', 'commodity_id', 'com_broccoli');
```

## Mock → real: exactly what changes

Only the **body of `load()`** (and optionally the filter execution) moves server-side. The verbs (`get`, `getOne`, `related`) and every call site stay byte-for-byte identical.

| Entity group | Mock source (now) | Real source (later) | What you change |
|---|---|---|---|
| commodities, origins, suppliers, users | JSON | SQLite table | `load()` → `SELECT * FROM {entity}` |
| price_records, weather_signals, trade_flows | JSON | USDA MMN / Open-Meteo / GATS-CIMT fetchers → SQLite | one fetcher per API, write to same table |
| internal_cost/yield/margin, sales_orders, quality_issues | JSON | D365 + PowerApps export → SQLite | export contract per source; **effective_cost formula stays server-side** |
| inventory, inbound_loads, facility | JSON | D365/ERP stock + logistics export → SQLite | one export per feed; `weather_note`/staleness computed server-side at ingest |
| forecasts, forecast_accuracy, alerts | JSON | Prophet/scikit pre-compute job → SQLite | scheduled job writes rows incl. `rank_score`; UI still just reads |
| science_profiles | JSON | Obsidian vault → chunk/embed (Voyage → sqlite-vec); RAG retrieval | `getOne` becomes a retrieval call, same shape |
| pulse_briefs, learn_cards, wire_items, issue_notes | JSON | generated/authored → SQLite | same tables, same shapes |

Because the mock JSON **shapes are the real schema** (the data dictionary is the contract), the real store is created by `CREATE TABLE` statements that mirror these fields. No component learns anything new.

## Non-negotiables baked into the seam

1. **Effective cost is computed server-side, never in a component.** `effective_cost_cad` arrives pre-computed in both mock and real. The UI displays it; it never divides.
2. **Tenant boundary.** Internal files (cost, yield, margin, sales, quality) are the only tenant-scoped data. In multi-tenant later, `load()` for those entities adds a tenant filter; external files (price, weather, trade, science, wire, learn) stay shared. The split is already clean here — no internal field leaks into a shared file.
3. **Freshness gate.** `sources.status` + `last_sync` drive the staleness UI. When a source is `amber`/stale, screens can gray the affected figures — the flag already exists in mock (see `inventory.stale`).
4. **Ranking and scoring are pre-computed, never in the UI.** `alerts.rank_score` (severity × margin-impact × recency) arrives ready to sort. The agent references it; it never scores. Same for `effective_cost` and `forecast_accuracy`.
5. **Provenance classes travel with values.** hard-signal / pre-computed / science / inference (see dictionary). The UI types every surfaced number so the user knows what backs it. The agent only *speaks* in the `inference` class.

## To run the mockup

Load these 27 files as project data: commodities, origins, suppliers, facility, users, sources, ingestion_runs, price_records, weather_signals, trade_flows, sales_orders, quality_issues, inventory, inbound_loads, internal_yield, internal_cost, margin_snapshots, forecasts, forecast_accuracy, alerts, science_profiles, pulse_briefs, learn_cards, wire_items, issue_notes, canonical_queries, query_log.

Serve the folder so `fetch('/data/*.json')` resolves (any static server). In CD, load the JSON files as project data and point `load()` at them. That is the whole backend for the mockup.
