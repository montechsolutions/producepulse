# CD v2.2 — Concept Harvest & Verdict

My read on `Produce_Pulse_v2_2_dc__1_.html`. You're right to dislike the *execution* — but it carries several strong concepts the chat build missed. I've folded the good ones into the package and flagged the one fatal flaw to not carry forward.

## Verdict in one line
It's a better **concept map** than mine and a worse **foundation** than mine. It surfaces ideas I under-weighted; it's built on a hardcoded data bank (`this.bank()`) baked into the component — the exact anti-pattern the data-layer contract exists to prevent. Keep its ideas, keep my seam.

## Concepts harvested (now in the package)

1. **Ranked stories, not a flat alert feed.** Its front page ranks the top 3 by an explicit model — severity × margin-impact × recency — and each story ends in an **action verb** (what to *do*, not just what happened). → added `rank_score` + `margin_impact_cad` + `ask_seed` to `alerts` (pre-computed, agent never scores); rewrote the Pulse prompt around ranked stories.

2. **"On plan" collapse.** Commodities that are fine collapse behind a toggle so the screen only shows what needs attention. → in the Pulse prompt.

3. **Stock on hand as the sharpest panel.** On hand / consumed / produced / **yield-on-stock vs historical** / 7-snapshot trend / staleness — real D365 operational data. I had *no inventory entity at all*; this was my biggest gap. → new `inventory.json` (168 rows) + Stock panel in Commodity Detail.

4. **Inbound loads + a real origin map.** In-transit loads (origin, status, qty, ETA, lot, **load weather**), and an origin map with volume-sized markers, a **dashed inbound arc**, and the **DC/facility marker** — supply lines converging on the plant, not just dots. → new `inbound_loads.json` (21) + `facility.json` (1) + rewritten origin-map and Inbound Loads panels.

5. **Provenance typing.** Its Ask view types every answer as **hard-signal / pre-computed / science / inference**, and labels every panel with its data layer ("retrieved (RAG), not re-synthesized", "agent references, never plots", "authored at seed"). This makes the pre-compute architecture legible and builds trust. → added a provenance-class table to the dictionary and the chip/legend pattern to Prompt 0 + Ask.

6. **Model-trust surface.** A "forecast accuracy — how much to trust the forward numbers" card (pred vs actual · 8 cycles). Adoption depends on trust; I had forecasts but no accuracy signal. → new `forecast_accuracy.json` (24) + trust strips on Pulse and Commodity Detail.

7. **Receiving Check** as a first-class surface — pick an inbound commodity, get inspection guidance fused from origin weather + the defect atlas (INSPECT NOW checklist + HOLD guidance). Directly serves the QA/PowerApps persona. → new prompt.

8. **Diagnose from a photo** — upload/sample → match against defect atlas → mechanism (science) + context (origin + lot history) + rule-out. This is *the* justified live-agent/vision use case (matches your "vision reserved for live agent" note). → new prompt.

9. **Sales surface** — pricing by commodity + sales orders + KPI band. I had the data, no screen. → new prompt.

10. **Alerts route into Ask** ("click to ask"), and a **persistent right-hand alert rail** with per-layer freshness. → alert rail + `ask_seed` field.

11. **Cost transparency in the chrome** ("Sonnet · residual only · under $3 CAD/mo") and **cross-links** from a commodity into Ask / Receiving / Diagnose. → Prompt 0 chrome + detail header.

## Concepts rejected (do not carry forward)

- **The hardcoded `bank()` data.** All mock data lives inside the React component. That is what makes a mock→real swap a rewrite. The package keeps data in standalone JSON behind `dataLayer.get/getOne/related` — one fetcher edit per source and nothing in the UI changes.
- **"Monthly Briefing" as the only brief.** Kept the weekly Pulse Brief as the operating cadence; monthly is a rollup view later, not the primary.
- **Decorative landmasses on the origin map.** Fine as light shapes, but the map stays a coordinate plot (no live tiles) for cost — markers + arc + DC carry the meaning.

## What my package still does better (keep)

- The **data-layer seam** and the **schema-as-contract** (dictionary = your future `CREATE TABLE`s).
- The **canonical query catalog** as an acceptance test.
- **Effective cost = raw ÷ yield** named as the hero lens (its UI shows margin but doesn't foreground the division as sharply).
- Clean **tenant boundary** (no internal field in a shared file).

## Net change to the build
Data model: **23 → 27 files, 5,595 → 5,809 rows** (added inventory, inbound_loads, facility, forecast_accuracy; enriched alerts + commodities). Screens: **8 → 11 prompts** (added Receiving, Diagnose, Sales; upgraded Pulse, Commodity Detail, Ask, Prompt 0). All harvested, none invented.
