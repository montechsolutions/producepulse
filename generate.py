#!/usr/bin/env python3
"""Generate internally-consistent, cross-referential mock data for the Produce Pulse data hub.
All IDs are stable, human-readable strings. Cross-references resolve across files.
Deterministic (seeded) so re-runs are identical."""
import json, math, random
from datetime import date, timedelta

random.seed(42)
OUT = "/home/claude/build/data"
TODAY = date(2026, 6, 29)          # anchor "now" for the mockup
DAYS = 90                          # daily series window
WEEKS = 13                         # weekly snapshot window

def d(offset):                     # date helper -> ISO string
    return (TODAY - timedelta(days=offset)).isoformat()

def w(weeks_ago):
    return (TODAY - timedelta(weeks=weeks_ago)).isoformat()

def dump(name, rows):
    with open(f"{OUT}/{name}.json", "w") as f:
        json.dump(rows, f, indent=2)
    print(f"{name}.json  ->  {len(rows)} rows")

# ---------------------------------------------------------------- ORIGINS
origins = [
    ("org_salinas",   "Salinas Valley",   "USA", "California",        36.68, -121.66, "Apr-Nov"),
    ("org_yuma",      "Yuma",             "USA", "Arizona",           32.69, -114.63, "Nov-Mar"),
    ("org_oxnard",    "Oxnard",           "USA", "California",        34.20, -119.18, "Year-round"),
    ("org_bakersfield","Bakersfield",     "USA", "California",        35.37, -119.02, "May-Oct"),
    ("org_imperial",  "Imperial Valley",  "USA", "California",        32.85, -115.57, "Dec-Mar"),
    ("org_michoacan", "Michoacán",        "MEX", "Michoacán",         19.57, -101.71, "Year-round"),
    ("org_culiacan",  "Culiacán",         "MEX", "Sinaloa",           24.81, -107.39, "Nov-May"),
    ("org_cflorida",  "Central Florida",  "USA", "Florida",          28.02, -81.73,  "Nov-May"),
    ("org_georgia",   "Southern Georgia", "USA", "Georgia",          31.58, -83.65,  "Apr-Jun"),
    ("org_leamington","Leamington",       "CAN", "Ontario (GH)",      42.05, -82.60,  "Year-round"),
    ("org_holland",   "Holland Marsh",    "CAN", "Ontario",          44.10, -79.58,  "Jul-Oct"),
    ("org_delta",     "Delta",            "CAN", "British Columbia",  49.09, -123.06, "Jun-Oct"),
]
dump("origins", [dict(id=i, name=n, country=c, region=r, lat=la, lon=lo, typical_season=s)
                 for (i,n,c,r,la,lo,s) in origins])
origin_ids = [o[0] for o in origins]

# ---------------------------------------------------------------- COMMODITIES
# (id, name, family, category, is_fresh_cut, base_yield%, unit, base_price_cad, [origin_ids], climacteric)
commodities = [
    ("com_romaine",   "Romaine Lettuce",   "Leafy Greens", "Vegetable", True, 62, "case (24ct)", 22.50, ["org_salinas","org_yuma"], False),
    ("com_iceberg",   "Iceberg Lettuce",   "Leafy Greens", "Vegetable", True, 58, "case (24ct)", 18.00, ["org_salinas","org_yuma"], False),
    ("com_spinach",   "Baby Spinach",      "Leafy Greens", "Vegetable", True, 78, "lb",           3.10, ["org_salinas","org_oxnard"], False),
    ("com_kale",      "Kale",              "Leafy Greens", "Vegetable", True, 70, "case (24ct)", 21.00, ["org_salinas","org_delta"], False),
    ("com_springmix", "Spring Mix",        "Leafy Greens", "Vegetable", True, 74, "lb",           4.25, ["org_salinas","org_oxnard"], False),
    ("com_broccoli",  "Broccoli",          "Brassica",     "Vegetable", True, 55, "case (14ct)", 24.00, ["org_salinas","org_culiacan"], False),
    ("com_cauliflower","Cauliflower",      "Brassica",     "Vegetable", True, 48, "case (12ct)", 26.50, ["org_salinas","org_yuma"], False),
    ("com_brussels",  "Brussels Sprouts",  "Brassica",     "Vegetable", True, 66, "case (25lb)", 42.00, ["org_salinas","org_delta"], False),
    ("com_onion_yel", "Yellow Onion",      "Allium",       "Vegetable", True, 84, "sack (50lb)", 19.50, ["org_bakersfield","org_imperial"], False),
    ("com_onion_red", "Red Onion",         "Allium",       "Vegetable", True, 82, "sack (25lb)", 17.00, ["org_bakersfield","org_imperial"], False),
    ("com_garlic",    "Garlic",            "Allium",       "Vegetable", True, 88, "case (30lb)", 78.00, ["org_bakersfield","org_michoacan"], False),
    ("com_carrot",    "Carrot",            "Root",         "Vegetable", True, 80, "sack (50lb)", 23.00, ["org_bakersfield","org_holland"], False),
    ("com_beet",      "Beet",              "Root",         "Vegetable", True, 72, "case (25lb)", 20.00, ["org_holland","org_delta"], False),
    ("com_radish",    "Radish",            "Root",         "Vegetable", True, 68, "case (24ct)", 16.50, ["org_salinas","org_holland"], False),
    ("com_honeydew",  "Honeydew Melon",    "Cucurbit",     "Fruit",     True, 52, "case (5-6ct)", 28.00, ["org_imperial","org_culiacan"], True),
    ("com_cantaloupe","Cantaloupe",        "Cucurbit",     "Fruit",     True, 50, "case (9ct)",  25.00, ["org_imperial","org_culiacan"], True),
    ("com_watermelon","Watermelon",        "Cucurbit",     "Fruit",     True, 46, "bin (36ct)", 210.00, ["org_cflorida","org_georgia"], False),
    ("com_cucumber",  "Cucumber",          "Cucurbit",     "Vegetable", True, 76, "case (24ct)", 22.00, ["org_leamington","org_culiacan"], False),
    ("com_tomato_rom","Roma Tomato",       "Solanaceae",   "Vegetable", True, 70, "case (25lb)", 24.00, ["org_culiacan","org_leamington"], True),
    ("com_tomato_chy","Cherry Tomato",     "Solanaceae",   "Vegetable", True, 88, "flat (12pt)", 26.00, ["org_leamington","org_culiacan"], True),
    ("com_pepper_bel","Bell Pepper",       "Solanaceae",   "Vegetable", True, 72, "case (25lb)", 30.00, ["org_leamington","org_culiacan"], False),
    ("com_cilantro",  "Cilantro",          "Herb",         "Herb",      True, 64, "case (30ct)", 18.00, ["org_oxnard","org_culiacan"], False),
    ("com_parsley",   "Parsley",           "Herb",         "Herb",      True, 66, "case (30ct)", 19.00, ["org_oxnard","org_salinas"], False),
    ("com_mango",     "Mango",             "Tropical",     "Fruit",     True, 58, "case (10-12ct)", 15.50, ["org_michoacan","org_culiacan"], True),
]
def build_calendar(orig):
    # 12-month origin handoff: alternate the commodity's origins across the year by simple blocks
    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    n = len(orig)
    cal = []
    for mi, mo in enumerate(months):
        oid = orig[(mi // max(1, 12 // max(1, n))) % n]
        # mark a handoff month where the origin index changes
        prev = orig[((mi-1) // max(1, 12 // max(1, n))) % n] if mi > 0 else oid
        cal.append(dict(month=mo, origin_id=oid, handoff=(oid != prev)))
    return cal

dump("commodities", [dict(id=i, name=n, family=fam, category=cat, is_fresh_cut=fc,
                          default_yield_pct=y, unit=u, base_price_cad=p, origin_ids=orig,
                          climacteric=cl, science_profile_id=f"sci_{i.split('_',1)[1]}",
                          sourcing_calendar=build_calendar(orig))
                     for (i,n,fam,cat,fc,y,u,p,orig,cl) in commodities])
com_ids   = [c[0] for c in commodities]
com_map   = {c[0]: c for c in commodities}

# ---------------------------------------------------------------- SUPPLIERS
sup_names = [
    ("sup_taylor",   "Taylor Fresh Farms",      "org_salinas"),
    ("sup_duda",     "Duda Farm Fresh Foods",   "org_oxnard"),
    ("sup_grimmway", "Grimmway Farms",          "org_bakersfield"),
    ("sup_church",   "Church Brothers",         "org_salinas"),
    ("sup_delcabo",  "Del Cabo Cooperative",    "org_culiacan"),
    ("sup_naturesw", "Nature's Wonder Produce",  "org_imperial"),
    ("sup_mucci",    "Mucci Farms",             "org_leamington"),
    ("sup_gwillim",  "Gwillimdale Farms",       "org_holland"),
    ("sup_windset",  "Windset Farms",           "org_delta"),
    ("sup_ciruli",   "Ciruli Brothers",         "org_michoacan"),
]
dump("suppliers", [dict(id=i, name=n, origin_id=o,
                        reliability_score=round(random.uniform(0.82, 0.98), 2))
                   for (i,n,o) in sup_names])

# ---------------------------------------------------------------- SOURCES (data hub registry)
sources = [
    ("src_usda_mmn",  "USDA My Market News",     "market_price",       "daily",   "green", "REST API (free key)"),
    ("src_gats",      "USDA FAS GATS",           "trade_flow",         "monthly", "green", "Bulk export"),
    ("src_cimt",      "StatsCan CIMT",           "trade_flow",         "monthly", "amber", "CSV (CAD-native)"),
    ("src_openmeteo", "Open-Meteo",              "weather",            "daily",   "green", "REST API (no key)"),
    ("src_d365",      "Dynamics 365 / ERP",      "internal_erp",       "daily",   "green", "Scheduled export"),
    ("src_powerapps", "PowerApps QA Capture",    "internal_powerapps", "realtime","amber", "Dataverse connector"),
]
dump("sources", [dict(id=i, name=n, type=t, cadence=cad, status=st, connector=conn,
                      last_sync=d(random.randint(0,2)),
                      record_count=random.randint(1200, 48000))
                 for (i,n,t,cad,st,conn) in sources])

# ---------------------------------------------------------------- INGESTION RUNS
runs = []
rid = 0
for (sid, _n, _t, _cad, st, _c) in sources:
    for off in range(0, 14):
        ok = not (st == "amber" and random.random() < 0.18)
        rid += 1
        runs.append(dict(
            id=f"run_{rid:04d}", source_id=sid, timestamp=d(off),
            status="success" if ok else "failed",
            rows_ingested=0 if not ok else random.randint(40, 3200),
            duration_ms=random.randint(300, 9000),
            error=None if ok else "Connector timeout — retried, partial rows dropped"))
dump("ingestion_runs", runs)

# ---------------------------------------------------------------- PRICE RECORDS (daily series)
markets = {"org_salinas":"Los Angeles Terminal","org_yuma":"Los Angeles Terminal",
           "org_oxnard":"Los Angeles Terminal","org_bakersfield":"Los Angeles Terminal",
           "org_imperial":"San Francisco Terminal","org_culiacan":"Nogales Crossing",
           "org_michoacan":"Nogales Crossing","org_cflorida":"Atlanta Terminal",
           "org_georgia":"Atlanta Terminal","org_leamington":"Toronto Terminal (OFT)",
           "org_holland":"Toronto Terminal (OFT)","org_delta":"Vancouver Terminal"}
price_records = []
# pre-plan a spike per a few commodities so charts show events
spike_plan = {"com_romaine":(24,1.55),"com_broccoli":(12,1.40),"com_cilantro":(31,1.70),
              "com_honeydew":(18,1.35),"com_mango":(40,1.28),"com_cauliflower":(7,1.45)}
pid = 0
for (cid,_n,_f,_c,_fc,_y,_u,base,origs,_cl) in commodities:
    spike_at, spike_mag = spike_plan.get(cid, (None, 1.0))
    for off in range(DAYS, -1, -1):
        # seasonal drift + noise
        seasonal = 1 + 0.06*math.sin((DAYS-off)/14.0)
        noise = random.uniform(0.95, 1.05)
        spike = 1.0
        if spike_at is not None and abs((DAYS-off) - (DAYS-spike_at)) <= 4:
            spike = spike_mag * (1 - abs((DAYS-off)-(DAYS-spike_at))/6.0) + (1 - (spike_mag-1))*0
            spike = max(spike, 1.0)
        price = round(base * seasonal * noise * spike, 2)
        origin = origs[0] if (DAYS-off) % 7 < 4 else origs[-1]
        pid += 1
        price_records.append(dict(
            id=f"prc_{pid:05d}", commodity_id=cid, origin_id=origin,
            source_id="src_usda_mmn", market=markets.get(origin,"—"),
            date=d(off), price_cad=price, unit=com_map[cid][6]))
dump("price_records", price_records)

# ---------------------------------------------------------------- WEATHER SIGNALS (daily per origin)
weather = []
wid = 0
for (oid,_n,_c,_r,lat,_lo,_s) in origins:
    base_t = 26 - (abs(lat)-30)*0.6
    for off in range(DAYS, -1, -1):
        th = round(base_t + 6*math.sin((DAYS-off)/12.0) + random.uniform(-3,3), 1)
        tl = round(th - random.uniform(8,14), 1)
        pr = round(max(0, random.gauss(2, 5)), 1)
        anomaly = th > base_t + 9 or tl < 2 or pr > 18
        wid += 1
        weather.append(dict(
            id=f"wx_{wid:05d}", origin_id=oid, source_id="src_openmeteo", date=d(off),
            temp_high_c=th, temp_low_c=tl, precip_mm=pr,
            gdd=round(max(0,(th+tl)/2 - 10),1),
            anomaly_flag=bool(anomaly)))
dump("weather_signals", weather)

# ---------------------------------------------------------------- TRADE FLOWS (monthly)
trade = []
tid = 0
for (cid,_n,_f,_c,_fc,_y,_u,_p,origs,_cl) in commodities:
    for m in range(6):
        oc = "MEX" if "culiacan" in origs[0] or "michoacan" in origs[0] else "USA"
        tid += 1
        trade.append(dict(
            id=f"trd_{tid:04d}", commodity_id=cid, origin_country=oc, dest_country="CAN",
            date=w(m*4), volume_kg=random.randint(18000, 240000),
            value_cad=random.randint(45000, 620000),
            source_id="src_cimt" if oc=="USA" else "src_gats"))
dump("trade_flows", trade)

# ---------------------------------------------------------------- INTERNAL: YIELD, COST, MARGIN (weekly)
yield_recs, cost_recs, margin_recs = [], [], []
yid = cidx = midx = 0
# build weekly avg price per commodity for margin calc
def week_avg_price(cid, weeks_ago):
    lo = weeks_ago*7; hi = lo+7
    xs = [r["price_cad"] for r in price_records
          if r["commodity_id"]==cid and lo <= (TODAY - date.fromisoformat(r["date"])).days < hi]
    return round(sum(xs)/len(xs),2) if xs else com_map[cid][7]

for (cid,_n,_f,_c,_fc,base_y,_u,base_p,_origs,_cl) in commodities:
    prev_margin = None
    for wk in range(WEEKS, -1, -1):
        drift = random.uniform(-6, 4)
        actual_y = round(min(96, max(38, base_y + drift)), 1)
        exp_y = float(base_y)
        yid += 1
        yield_recs.append(dict(id=f"yld_{yid:04d}", commodity_id=cid, week=w(wk),
                               expected_yield_pct=exp_y, actual_yield_pct=actual_y,
                               variance_pts=round(actual_y-exp_y,1)))
        raw = week_avg_price(cid, wk)
        contract = round(raw * random.uniform(0.92, 1.02), 2)
        eff_cost = round(contract / (actual_y/100.0), 2)     # KEY METRIC
        cidx += 1
        cost_recs.append(dict(id=f"cst_{cidx:04d}", commodity_id=cid, week=w(wk),
                              contract_rate_cad=contract, market_rate_cad=raw,
                              yield_pct=actual_y, effective_cost_cad=eff_cost))
        sell = round(eff_cost * random.uniform(1.10, 1.34), 2)
        margin_pct = round((sell-eff_cost)/sell*100, 1)
        delta = round(margin_pct - prev_margin, 1) if prev_margin is not None else 0.0
        prev_margin = margin_pct
        midx += 1
        margin_recs.append(dict(id=f"mgn_{midx:04d}", commodity_id=cid, week=w(wk),
                                raw_price_cad=raw, yield_pct=actual_y,
                                effective_cost_cad=eff_cost, sell_price_cad=sell,
                                margin_pct=margin_pct, margin_delta_wow_pts=delta))
dump("internal_yield", yield_recs)
dump("internal_cost", cost_recs)
dump("margin_snapshots", margin_recs)

# ---------------------------------------------------------------- SALES ORDERS
sales = []
customers = ["Loblaw FreshCo","Sobeys Ontario","Metro QC","Costco West","GFS Foodservice","Sysco Canada"]
sid2 = 0
for (cid,_n,_f,_c,_fc,_y,_u,base_p,_origs,_cl) in commodities:
    for off in range(0, DAYS, random.choice([3,4,5])):
        sid2 += 1
        sales.append(dict(id=f"so_{sid2:05d}", commodity_id=cid, date=d(off),
                          qty=random.randint(20, 480), unit=com_map[cid][6],
                          revenue_cad=round(random.randint(20,480)*base_p*random.uniform(1.1,1.35),2),
                          customer=random.choice(customers), source_id="src_d365"))
dump("sales_orders", sales)

# ---------------------------------------------------------------- QUALITY ISSUES (~5 months, PowerApps)
qtypes = ["decay","bruising","discoloration","dehydration","foreign material","temperature abuse","size out-of-spec","insect damage"]
quality = []
qid = 0
for _ in range(140):
    cid = random.choice(com_ids)
    off = random.randint(0, 150)
    sev = random.choice(["low","low","medium","medium","high"])
    qid += 1
    quality.append(dict(id=f"qa_{qid:04d}", commodity_id=cid, date=d(off),
                        issue_type=random.choice(qtypes), severity=sev,
                        qty_affected_units=random.randint(2, 90),
                        source_id="src_powerapps",
                        note="Flagged at receiving inspection" if random.random()<0.6 else "Caught on line QC"))
dump("quality_issues", quality)

# ---------------------------------------------------------------- FORECASTS (next 4 weeks, price & yield)
forecasts = []
fid = 0
for (cid,_n,_f,_c,_fc,base_y,_u,base_p,_origs,_cl) in commodities:
    last_price = week_avg_price(cid, 0)
    last_yield = [r for r in yield_recs if r["commodity_id"]==cid][-1]["actual_yield_pct"]
    for h in range(1, 5):
        pdir = random.uniform(-0.04, 0.06)
        pv = round(last_price * (1 + pdir*h), 2)
        ydir = random.uniform(-2.5, 1.2)
        yv = round(min(96, max(38, last_yield + ydir*h)), 1)
        fid += 1
        forecasts.append(dict(id=f"fc_{fid:04d}", commodity_id=cid, metric="price",
                              horizon_date=w(-h), predicted_value=pv,
                              conf_lower=round(pv*0.93,2), conf_upper=round(pv*1.07,2),
                              model="Prophet"))
        fid += 1
        forecasts.append(dict(id=f"fc_{fid:04d}", commodity_id=cid, metric="yield",
                              horizon_date=w(-h), predicted_value=yv,
                              conf_lower=round(yv-3,1), conf_upper=round(yv+3,1),
                              model="Prophet"))
dump("forecasts", forecasts)

# ---------------------------------------------------------------- ALERTS (derived from margin/yield/quality)
alerts = []
aid = 0
SEV_W = {"high": 3.0, "medium": 2.0, "low": 1.0}
def add_alert(cid, atype, sev, msg, fc=None):
    global aid
    aid += 1
    off = random.randint(0, 6)
    # margin impact: scale to the commodity's unit price so bigger-ticket items rank higher
    impact = round(com_map[cid][7] * random.uniform(0.04, 0.16), 2)
    recency_w = round(1.0 + (6 - off) / 6.0, 2)          # newer => higher
    rank = round(SEV_W[sev] * (1 + impact / 50.0) * recency_w, 3)  # PRE-COMPUTED, agent never scores
    alerts.append(dict(id=f"alr_{aid:04d}", commodity_id=cid, type=atype, severity=sev,
                       triggered_date=d(off), message=msg,
                       status=random.choice(["open","open","acknowledged","resolved"]),
                       forecast_id=fc, margin_impact_cad=impact, rank_score=rank,
                       ask_seed=f"Why is {com_map[cid][1]} showing a {atype.replace('_',' ')} alert?"))
# margin-at-risk where latest margin low or falling hard
for cid in com_ids:
    latest = [m for m in margin_recs if m["commodity_id"]==cid][-1]
    if latest["margin_pct"] < 14 or latest["margin_delta_wow_pts"] < -3:
        nm = com_map[cid][1]
        add_alert(cid, "margin_at_risk", "high",
                  f"{nm} margin at {latest['margin_pct']}% — effective cost ${latest['effective_cost_cad']}/"
                  f"{com_map[cid][6]} on {latest['yield_pct']}% yield. Raw price ÷ yield is amplifying the squeeze.")
# price spikes
for cid, (at, mag) in spike_plan.items():
    add_alert(cid, "price_spike", "medium",
              f"{com_map[cid][1]} spot price up ~{int((mag-1)*100)}% vs prior week on tightening supply.")
# yield drops
for cid in random.sample(com_ids, 5):
    yl = [y for y in yield_recs if y["commodity_id"]==cid][-1]
    add_alert(cid, "yield_drop", "medium",
              f"{com_map[cid][1]} actual yield {yl['actual_yield_pct']}% vs {yl['expected_yield_pct']}% expected "
              f"({yl['variance_pts']} pts). Check incoming quality.")
# quality clusters
for cid in random.sample(com_ids, 4):
    add_alert(cid, "quality", "low",
              f"{com_map[cid][1]}: multiple quality flags logged this week in QA capture.")
# staleness gate
add_alert("com_watermelon", "staleness", "low",
          "Watermelon stock signal is >48h old — freshness gate held some figures back until next sync.")
dump("alerts", alerts)

# ---------------------------------------------------------------- SCIENCE PROFILES
sci = []
for (cid,name,fam,cat,_fc,_y,_u,_p,_origs,cl) in commodities:
    key = cid.split('_',1)[1]
    sci.append(dict(
        id=f"sci_{key}", commodity_id=cid, common_name=name, family=fam,
        climacteric=cl,
        taxonomy=f"{name} — {fam} family. Fresh-cut processing grade.",
        phenology="Seeding → vegetative growth → maturation → harvest window; timing shifts with heat units (GDD).",
        defect_mechanisms=("Primary defects trace to membrane breakdown, water loss, and microbial ingress. "
                           "Mechanical injury at cut surfaces accelerates enzymatic browning and respiration."),
        postharvest_physiology=("Respiration and ethylene sensitivity drive shelf life. "
                                + ("Climacteric — ripens post-harvest; ethylene management critical. " if cl
                                   else "Non-climacteric — no post-harvest ripening; hold cold and stable. ")),
        respiration_rate=f"{random.randint(3,45)} mg CO2/kg·h at 5°C",
        chilling_threshold=f"{random.choice([0,2,4,7,10])}°C" if cl or cat=="Fruit" else "0–2°C safe",
        weather_quality_chain=("Heat stress pre-harvest → elevated field heat → faster respiration → shorter cut-life. "
                               "Excess rain near harvest → tissue softening and decay pressure."),
        sourcing_calendar="See origin seasonality; overlaps managed to avoid supply gaps.",
        source_ref="Synthesized from postharvest literature; validated seed profile (honeydew methodology)."))
dump("science_profiles", sci)

# ---------------------------------------------------------------- WIRE ITEMS (3 lanes; mango standing)
wire = []
wid2 = 0
wire_seed = [
    ("market","Lettuce markets firm as Salinas transitions to Huron","Cooler nights slowed growth; expect tighter romaine and iceberg supply for 2–3 weeks.","USDA MMN","com_romaine",False),
    ("market","Broccoli spot prices climb on Mexican crossing delays","Nogales volumes down week-over-week; foodservice demand steady.","Trade desk","com_broccoli",False),
    ("produce","INSV pressure reported in coastal California spinach","Impatiens necrotic spot virus flagged in several fields; monitor tip burn and yield.","LGMA bulletin","com_spinach",False),
    ("produce","Ontario greenhouse cucumber quality strong this cycle","Leamington reports excellent grade-out; expect stable cut-cucumber yields.","Grower report","com_cucumber",False),
    ("logistics","Reefer capacity tightening on Nogales–Toronto lane","Rates up modestly; build a day of buffer on cross-border cucurbits.","Carrier notice","com_honeydew",False),
    ("logistics","Border wait times normalizing after holiday backlog","Crossing times back to baseline; no action needed.","Freight desk",None,False),
    ("market","Mango market watch — Michoacán volumes rising","Ataulfo and Tommy Atkins crossing steadily; pricing softening into peak. Standing weekly feature.","Trade desk","com_mango",True),
    ("produce","Carrot sizing running small out of Bakersfield","Heat pushed early bulking; expect more offgrade on jumbo specs.","Grower report","com_carrot",False),
    ("market","Cilantro spikes on short Oxnard supply","Herb availability tight; substitute or pre-buy where menus allow.","USDA MMN","com_cilantro",False),
    ("logistics","BC wildfire smoke advisories — no lane impact yet","Delta origins operating normally; monitoring air-quality closures.","Ops",None,False),
]
for lane, head, body, src, cid, standing in wire_seed:
    wid2 += 1
    wire.append(dict(id=f"wire_{wid2:03d}", lane=lane, headline=head, body=body,
                     source=src, commodity_id=cid, is_standing=standing,
                     published_date=d(random.randint(0,5))))
dump("wire_items", wire)

# ---------------------------------------------------------------- LEARN CARDS (Did You Know)
learn = []
lid = 0
learn_seed = [
    ("science","Why cut lettuce browns","Cutting ruptures cells, releasing enzymes that oxidize phenols into brown pigments. Cold + low O2 slows it.","com_iceberg"),
    ("science","Climacteric vs non-climacteric","Climacteric fruit (melon, tomato, mango) ripen after harvest via ethylene. Lettuce and most veg do not.",None),
    ("market","What 'effective cost' really means","For a processor, cost = raw price ÷ yield. A 55% yield doubles your paper price into real cost.","com_broccoli"),
    ("market","Reading a terminal market report","USDA MMN quotes are FOB shipping-point ranges, not delivered — add freight to compare to contracts.",None),
    ("logistics","The cold chain's weakest link","Most temperature abuse happens at dock transfers, not in transit. Watch receiving, not just the reefer.",None),
    ("ops","Why yield variance predicts margin","A 5-point yield drop can erase more margin than a 5% price rise — it hits the denominator.","com_cauliflower"),
    ("science","Chilling injury isn't freezing","Some crops (cucumber, mango) suffer damage above 0°C — pitting and decay from holding too cold.","com_cucumber"),
    ("market","Why Mexican volume moves your price","Nogales crossings set the floor for many winter items; delays there ripple to your contracts.","com_mango"),
]
for cat, title, body, cid in learn_seed:
    lid += 1
    learn.append(dict(id=f"learn_{lid:03d}", title=title, body=body, category=cat,
                      commodity_id=cid, source_ref="Produce Intel science library"))
dump("learn_cards", learn)

# ---------------------------------------------------------------- DESK NOTES (issue_note)
notes = []
nid = 0
note_seed = [
    ("short","Romaine short on Tuesday build","Taylor confirmed 40 cases short; covered with Church Brothers spot at +$3.","com_romaine","open",[("user","Buyer flagged short at 6am build."),("agent","Salinas is tightening (see Wire). Suggest locking a backup grower this week."),("user","Agreed, sourcing from Church.")]),
    ("quality","Cauliflower discoloration at receiving","Two pallets showed browning; QA held for inspection. Likely field heat.","com_cauliflower","open",[("user","Receiving flagged browning on Culiacán load."),("agent","Cauliflower yield is already running low this week — recommend downgrade not reject if usable.")]),
    ("delay","Nogales crossing delay on honeydew","Reefer held 8h at border; product landed warm, prioritized for immediate run.","com_honeydew","resolved",[("user","Load stuck at Nogales."),("agent","Honeydew is climacteric and chill-sensitive — run first, don't hold cold too long.")]),
    ("load","Mixed load short-dated cilantro","Cilantro on combined load arrived 2 days shorter shelf than spec.","com_cilantro","open",[("user","Cilantro dated tight."),("agent","Cilantro market is spiking too — worth a supplier conversation on rotation.")]),
    ("general","Set up standing mango review","Weekly mango feature agreed; track Michoacán volume + price into peak.","com_mango","resolved",[("user","Let's watch mango weekly."),("agent","Added as standing Wire feature.")]),
]
for tag, title, body, cid, status, thread in note_seed:
    nid += 1
    notes.append(dict(id=f"note_{nid:03d}", title=title, body=body, tag=tag,
                      commodity_id=cid, status=status,
                      created_date=d(random.randint(1,9)),
                      resolved_date=d(random.randint(0,1)) if status=="resolved" else None,
                      thread=[dict(role=r, message=m,
                                   timestamp=d(random.randint(0,9))) for (r,m) in thread]))
dump("issue_notes", notes)

# ---------------------------------------------------------------- PULSE BRIEF (weekly report)
movers = sorted(
    [m for m in margin_recs if m["week"]==margin_recs[-1]["week"] or True],
    key=lambda x: x["margin_delta_wow_pts"])
this_week = w(0)
latest_margins = [m for m in margin_recs if m["week"]==this_week]
down = sorted(latest_margins, key=lambda x: x["margin_delta_wow_pts"])[:3]
up   = sorted(latest_margins, key=lambda x: -x["margin_delta_wow_pts"])[:3]
def brief_section(m, direction):
    nm = com_map[m["commodity_id"]][1]
    return dict(commodity_id=m["commodity_id"], headline=f"{nm} margin {direction} to {m['margin_pct']}%",
                body=(f"Effective cost ${m['effective_cost_cad']}/{com_map[m['commodity_id']][6]} "
                      f"on {m['yield_pct']}% yield against a ${m['raw_price_cad']} raw price. "
                      f"Week-over-week margin move {m['margin_delta_wow_pts']} pts."),
                metrics=dict(margin_pct=m["margin_pct"], effective_cost=m["effective_cost_cad"],
                             yield_pct=m["yield_pct"], delta=m["margin_delta_wow_pts"]))
pulse = [dict(
    id="brief_2026w26", week=this_week, generated_date=d(0),
    summary=("Margins tightened this week on leafy and brassica items as the Salinas transition "
             "reduced yields while spot prices firmed. Cilantro and romaine saw the sharpest "
             "effective-cost moves. Cucurbit supply stable; mango softening into peak."),
    down_movers=[brief_section(m,"down") for m in down],
    up_movers=[brief_section(m,"up") for m in up],
    alerts_referenced=[a["id"] for a in alerts if a["severity"]=="high"][:5],
    freshness="All internal figures synced within 24h except watermelon stock (held by staleness gate).")]
dump("pulse_briefs", pulse)

# ---------------------------------------------------------------- CANONICAL QUERIES (the catalog / acceptance test)
canon = [
    ("q01","What should I watch this week?","briefing",["alerts","margin_snapshots","wire_items"]),
    ("q02","Why is broccoli margin down?","diagnosis",["margin_snapshots","internal_cost","internal_yield","price_records"]),
    ("q03","What's the effective cost of romaine right now?","margin",["internal_cost","internal_yield"]),
    ("q04","Which commodities are margin-at-risk in the next month?","forecast",["forecasts","alerts","margin_snapshots"]),
    ("q05","Is this honeydew load okay to hold cold?","science",["science_profiles"]),
    ("q06","Where is our cilantro coming from and what's the weather there?","sourcing",["commodities","origins","weather_signals"]),
    ("q07","What quality issues have we logged on cauliflower?","quality",["quality_issues"]),
    ("q08","How does Mexican volume affect mango pricing?","market",["trade_flows","price_records","wire_items"]),
    ("q09","Show me price trend for cherry tomato over 90 days","trend",["price_records"]),
    ("q10","What's driving the spinach alert?","diagnosis",["alerts","wire_items","weather_signals","internal_yield"]),
    ("q11","Which suppliers cover Salinas leafy greens?","sourcing",["suppliers","origins","commodities"]),
    ("q12","Summarize this week's pulse for the exec team","briefing",["pulse_briefs"]),
    ("q13","What open desk notes need attention?","ops",["issue_notes"]),
    ("q14","Is any source behind on syncing?","hub_health",["sources","ingestion_runs"]),
    ("q15","Forecasted yield for broccoli next 4 weeks?","forecast",["forecasts"]),
    ("q16","Teach me something about cut-lettuce shelf life","learn",["learn_cards","science_profiles"]),
    ("q17","Compare contract rate vs market rate for carrots","margin",["internal_cost"]),
    ("q18","What's the sell-through on cucumber this month?","sales",["sales_orders"]),
]
dump("canonical_queries", [dict(id=i, question=q, intent_type=t, data_layers=l,
                                example_answer_ref="agent-synthesized") for (i,q,t,l) in canon])

# ---------------------------------------------------------------- QUERY LOG (instrumentation sample)
qlog = []
q3 = 0
sample_qs = [c[1] for c in canon]
for off in range(0, 30):
    for _ in range(random.randint(1,4)):
        qq = random.choice(sample_qs)
        qc = next((c for c in canon if c[1]==qq), None)
        q3 += 1
        qlog.append(dict(id=f"ql_{q3:04d}", timestamp=d(off),
                         user=random.choice(["clinton","buyer2","ops_lead"]),
                         question=qq, intent=qc[2] if qc else "novel",
                         cost_cad=round(random.uniform(0.002, 0.05),3),
                         used_vision=random.random()<0.05))
dump("query_log", qlog)

# ---------------------------------------------------------------- USERS
users = [
    dict(id="clinton", name="Clinton", role="admin", home_view="dashboard"),
    dict(id="buyer2",  name="Procurement — Buyer", role="buyer", home_view="dashboard"),
    dict(id="ops_lead",name="Operations Lead",     role="ops",   home_view="desk_notes"),
    dict(id="exec1",   name="Executive",           role="exec",  home_view="pulse_brief"),
]
dump("users", users)

# ---------------------------------------------------------------- FACILITY (the plant / DC — origin-map convergence point)
facility = [dict(id="fac_goldenyield", name="Golden Yield DC", role="processing_facility",
                 city="Leamington, ON", lat=42.05, lon=-82.60,
                 note="Fresh-cut processing facility. Inbound loads converge here.")]
dump("facility", facility)

# ---------------------------------------------------------------- INVENTORY (stock on hand — 7 daily snapshots per commodity)
inventory = []
iiv = 0
for (cid,_n,_f,_c,_fc,base_y,_u,base_p,_origs,_cl) in commodities:
    on_hand = random.randint(80, 900)
    for off in range(6, -1, -1):
        consumed = random.randint(20, 160)
        produced = random.randint(15, 140)
        on_hand = max(0, on_hand - consumed + produced + random.randint(-20, 60))
        y_stock = round(min(96, max(38, base_y + random.uniform(-7, 3))), 1)
        iiv += 1
        # stale only on the oldest-tracked slow mover (watermelon) to mirror the staleness gate
        stale = (cid == "com_watermelon" and off == 0)
        inventory.append(dict(id=f"inv_{iiv:04d}", commodity_id=cid, date=d(off),
                              on_hand_units=on_hand, unit=com_map[cid][6],
                              consumed_units=consumed, produced_units=produced,
                              yield_on_stock_pct=y_stock,
                              historical_yield_pct=float(base_y),
                              stale=stale,
                              stale_note="Stock signal >48h old — held by freshness gate until next D365 sync." if stale else None,
                              source_id="src_d365"))
dump("inventory", inventory)

# ---------------------------------------------------------------- INBOUND LOADS (in-transit product toward the DC)
loads = []
lld = 0
load_status = ["in transit","in transit","at border","arriving today","arrived"]
for (cid,_n,_f,_c,_fc,_y,u,_p,origs,cl) in commodities:
    for _ in range(random.choice([0,1,1,2])):
        oid = random.choice(origs)
        wx = [x for x in weather if x["origin_id"]==oid][-1]
        st = random.choice(load_status)
        lld += 1
        loads.append(dict(id=f"load_{lld:04d}", commodity_id=cid, origin_id=oid,
                          facility_id="fac_goldenyield", status=st,
                          qty=random.randint(20, 520), unit=com_map[cid][6],
                          eta_date=d(random.randint(-3, 0)),
                          lot_code=f"LOT-{random.randint(10000,99999)}",
                          load_temp_c=round(random.uniform(1.5, 7.5), 1),
                          weather_note=(f"Origin ran warm ({wx['temp_high_c']}°C high) — "
                                        + ("climacteric, prioritize on arrival." if cl
                                           else "monitor for field heat at receiving.")
                                        if wx["anomaly_flag"] else
                                        f"Origin conditions normal ({wx['temp_high_c']}°C high)."),
                          source_id="src_d365"))
dump("inbound_loads", loads)

# ---------------------------------------------------------------- FORECAST ACCURACY (model-trust surface)
accuracy = []
for (cid,_n,_f,_c,_fc,_y,_u,_p,_origs,_cl) in commodities:
    acc = random.randint(72, 93)
    accuracy.append(dict(id=f"acc_{cid.split('_',1)[1]}", commodity_id=cid,
                         accuracy_pct=acc, cycles=8,
                         mape_pts=round((100-acc)/10.0, 1),
                         note=f"Predicted vs actual over 8 cycles. Trust the forward numbers to ~±{round((100-acc)/10.0,1)} pts."))
dump("forecast_accuracy", accuracy)

print("\nDONE.")