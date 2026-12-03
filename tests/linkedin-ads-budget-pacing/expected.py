#!/usr/bin/env python3
"""Recomputes every number in expected.md from input/. Standard library only.
Run from the repository root: python tests/linkedin-ads-budget-pacing/expected.py
Rules follow skills/linkedin-ads-budget-pacing/SKILL.md, Step 4.
"""
import csv
import datetime as dt
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET_CPL = 150.0  # from prompt.md
DAILY = list(csv.DictReader(open(os.path.join(HERE, "input", "adsets-daily.csv"), newline="", encoding="utf-8")))
SETTINGS = {r["ad_set_id"]: r for r in csv.DictReader(open(os.path.join(HERE, "input", "budget-settings.csv"), newline="", encoding="utf-8"))}

D = lambda s: dt.date.fromisoformat(s)
dates = sorted({D(r["Start Date (in UTC)"]) for r in DAILY})
as_of = dates[-1]
month_start = as_of.replace(day=1)
month_days = ((month_start.replace(day=28) + dt.timedelta(days=4)).replace(day=1) - month_start).days
print(f"Data {dates[0]} to {as_of}; month has {month_days} days")

res = {}
for k, s in SETTINGS.items():
    rows = sorted((r for r in DAILY if r["Ad Set ID"] == k), key=lambda r: r["Start Date (in UTC)"])
    spend = [float(r["Total Spent"]) for r in rows]
    leads = sum(int(r["Leads"]) for r in rows)
    actual = sum(spend)
    if s["budget_type"] == "lifetime":
        start, end = D(s["schedule_start"]), D(s["schedule_end"])
        total_days = (end - start).days + 1
        elapsed = (as_of - start).days + 1
        plan = float(s["lifetime_budget"])
    else:
        total_days, elapsed = month_days, (as_of - month_start).days + 1
        plan = float(s["monthly_plan"])
    expected = plan * elapsed / total_days  # even curve, the only one in the sample
    pace = actual / expected
    last7 = spend[-7:]
    avg7 = sum(last7) / 7
    remaining = total_days - elapsed
    proj = actual + avg7 * remaining
    run_out = None
    if s["budget_type"] == "lifetime" and proj > plan:
        left = plan - actual
        run_out = as_of + dt.timedelta(days=int(left // avg7) + 1)
        proj = plan
    zero_tail = 0
    for x in reversed(spend):
        if x > 0:
            break
        zero_tail += 1
    if zero_tail >= 3:
        verdict = "Stalled"
    elif pace > 1.10:
        verdict = "Ahead"
    elif pace < 0.90:
        verdict = "Behind"
    else:
        verdict = "On-track"
    db = float(s["daily_budget"]) if s["daily_budget"] else None
    over_days = max_pct = capped = weeks_over = None
    if db:
        over_days = sum(x > db for x in spend)
        max_pct = max(spend) / db
        capped = sum(x >= 0.95 * db for x in last7)
        weeks_over = []
        for i, d in enumerate(dates):
            if d.weekday() == 0 and i + 7 <= len(dates):
                w = sum(spend[i:i + 7])
                weeks_over.append((d.isoformat(), w, w > 7 * db))
    driver = []
    if verdict in ("Behind", "Stalled"):
        if s["active_ads"] == "0":
            driver.append("no active ads")
        if s["bid_strategy"] in ("Cost cap", "Manual bidding") and s["suggested_bid_range"]:
            lo = float(s["suggested_bid_range"].split("-")[0])
            if float(s["bid_or_cost_cap"]) < lo:
                driver.append(f"bid-limited: {s['bid_strategy']} {s['bid_or_cost_cap']} USD below suggested {s['suggested_bid_range']} USD")
        if s["audience_type"] in ("cold", "company list") and int(s["forecast_audience_size"]) < 15000:
            driver.append(f"audience-limited: {int(s['forecast_audience_size']):,} members, under about 15,000")
    edit_days = (as_of - D(s["last_edit"])).days
    cpl = actual / leads if leads else None
    res[k] = dict(name=s["ad_set_name"], actual=actual, expected=expected, pace=pace, verdict=verdict, avg7=avg7,
                  proj=proj, plan=plan, run_out=run_out, db=db, capped=capped, leads=leads, cpl=cpl,
                  edit_days=edit_days, driver=driver, remaining=remaining)
    print(f"\n{k} {s['ad_set_name']} ({s['budget_type']}, {s['bid_strategy']})")
    print(f"  spent {actual:,.2f} USD of expected {expected:,.2f} USD to date -> {pace:.0%} of pace -> {verdict}")
    print(f"  last 7 days average {avg7:.2f} USD/day; projected {proj:,.2f} USD of plan {plan:,.2f} USD ({proj / plan:.0%})"
          + (f"; lifetime budget runs out on {run_out}" if run_out else ""))
    if db:
        print(f"  days above daily budget {over_days}; highest day {max_pct:.0%} of daily budget (LinkedIn: up to 100% higher on a day)")
        for w in weeks_over:
            print(f"  week from {w[0]}: {w[1]:,.2f} USD vs 7x daily {7 * db:,.0f} USD -> {'ABOVE' if w[2] else 'within'}")
        print(f"  days at >= 95% of daily budget in the last 7: {capped}")
    print(f"  leads {leads}; cost per lead {cpl:.2f} USD" if cpl else f"  leads {leads}")
    print(f"  zero-spend days at the end: {zero_tail}; days since last edit: {edit_days}")
    if driver:
        print("  driver: " + "; ".join(driver))

# reallocation trigger
print("\nReallocation")
receivers = [k for k, r in res.items() if r["db"] and r["edit_days"] >= 7
             and r["capped"] >= 5 and r["leads"] >= 10 and r["cpl"] <= TARGET_CPL]
donors = [k for k, r in res.items() if r["db"] and r["verdict"] == "Behind"
          and r["edit_days"] >= 7 and r["remaining"] > 0 and r["plan"] > r["proj"]]
print(f"  receivers (>= 5 of last 7 days at 95% of budget, >= 10 leads, cost per lead <= {TARGET_CPL:.0f} USD): {receivers}")
print(f"  donors (Behind, no edit in the last 7 days): {donors}")
for d in donors:
    shortfall = res[d]["plan"] - res[d]["proj"]
    per_day = shortfall / res[d]["remaining"]
    for r in receivers:
        if d == r:
            continue
        donor_cap = 0.20 * res[d]["db"]
        receiver_cap = 0.20 * res[r]["db"]
        move = min(per_day, donor_cap, receiver_cap)
        print(f"  fire: {d} -> {r}: projected shortfall {shortfall:,.2f} USD ({per_day:.2f} USD/day over {res[d]['remaining']} days); "
              f"20% daily caps: {d} {donor_cap:.2f} USD, {r} {receiver_cap:.2f} USD -> "
              f"move {move:.2f} USD/day for {min(7, res[d]['remaining'])} days, then re-check")
