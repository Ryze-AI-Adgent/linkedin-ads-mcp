#!/usr/bin/env python3
"""Recomputes every number in expected.md from input/. Standard library only.
Run from the repository root: python tests/linkedin-ad-copy/expected.py
Rules follow skills/linkedin-ad-copy/SKILL.md, Steps 3 and 4.
"""
import csv
import itertools
import math
import os
from statistics import NormalDist

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = list(csv.DictReader(open(os.path.join(HERE, "input", "ads-30-days.csv"), newline="", encoding="utf-8")))
INTRO_SHOWN, INTRO_MAX, HEAD_SHOWN, HEAD_MAX = 150, 3000, 70, 200  # LinkedIn single image ad specs, checked 2026-12-01


def z(x1, n1, x2, n2):
    p = (x1 + x2) / (n1 + n2)
    if p == 0 or p == 1:
        return 0
    return (x1 / n1 - x2 / n2) / math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))


def limit(pairs):
    if pairs <= 1:
        return 1.96
    if pairs == 2:
        return 2.24
    if pairs <= 10:
        return 2.8
    if pairs <= 20:
        return 3.0
    if pairs <= 50:
        return 3.3
    return NormalDist().inv_cdf(1 - 0.05 / (2 * pairs))


def result(r):
    metric = "Leads" if r["Ad Set ID"] == "C1" else "Conversions"
    return int(r[metric])


for g in sorted({r["Ad Set ID"] for r in ROWS}):
    ads = [r for r in ROWS if r["Ad Set ID"] == g]
    clicks = sum(int(r["Clicks"]) for r in ads)
    res = sum(result(r) for r in ads)
    gcvr = res / clicks
    print(f"== {g} {ads[0]['Ad Set Name']}: ad set result rate {gcvr:.2%} ==")
    for r in ads:
        i, c, x, s = int(r["Impressions"]), int(r["Clicks"]), result(r), float(r["Total Spent"])
        li, lh = len(r["Introductory Text"]), len(r["Headline"])
        print(f"{r['Ad ID']}: CTR {c / i:.2%} (ctr ok {i >= 1000}); result rate {x / c:.2%} (ok {c * gcvr >= 10}, "
              f"{c * gcvr:.1f} expected); cost per result {s / x:.2f} USD ({x} on {s:.2f} USD); "
              f"intro {li} chars{' > 150, cut off' if li > INTRO_SHOWN else ''}; headline {lh} chars{' > 70, cut off' if lh > HEAD_SHOWN else ''}")
    for metric, ok, num, den in (("CTR", lambda r: int(r["Impressions"]) >= 1000, lambda r: int(r["Clicks"]), lambda r: int(r["Impressions"])),
                                 ("result rate", lambda r: int(r["Clicks"]) * gcvr >= 10, result, lambda r: int(r["Clicks"]))):
        el = [r for r in ads if ok(r)]
        pairs = list(itertools.combinations(el, 2))
        lim = limit(len(pairs))
        print(f"{metric}: {len(pairs)} pairs, limit |z| >= {lim}")
        for a, b in pairs:
            zz = z(num(a), den(a), num(b), den(b))
            lab = "proven" if abs(zz) >= lim else ("likely" if abs(zz) >= 1.64 and len(pairs) == 1 else "no proven difference")
            print(f"  {a['Ad ID']} vs {b['Ad ID']}: z = {zz:.2f} -> {lab}")

# sample size for the first test: CTR of the control A1, detect a 15% relative lift
p, d = 480 / 60000, 0.15
n = 16 * p * (1 - p) / (p * d) ** 2
print(f"\nLehr n per variant for CTR p={p:.4f}, d={d}: {n:,.0f} impressions; A1 serves {60000 / 30:,.0f} a day "
      f"-> about {2 * n / (60000 / 30):.0f} days for two variants at A1's volume")
d2 = 0.30
n2 = 16 * p * (1 - p) / (p * d2) ** 2
print(f"Lehr n per variant for a 30% lift: {n2:,.0f} impressions -> about {2 * n2 / (60000 / 30):.0f} days")
# the goal metric: lead rate = leads / clicks (Step 3 B), n = clicks; A1 gets 480 clicks in 30 days
pl, cpd = 62 / 480, 480 / 30
for dl in (0.30, 0.50):
    nl = math.ceil(16 * pl * (1 - pl) / (pl * dl) ** 2)
    days = 2 * nl / cpd
    print(f"Lehr n per variant for lead rate p={pl:.4f}, {dl:.0%} lift: {nl:,.0f} clicks -> about {days:.0f} days ({days / 7:.1f} weeks; {'over' if days > 56 else 'within'} 8 weeks)")

NEW = [
    ("intro", "Our 2026 survey of 400 operations leaders looked at where manual handoffs cost teams 6 hours a week."),
    ("headline", "Where ops teams lose 6 hours a week"),
    ("intro", "The 2026 report covers three ways to improve manual handoffs. It draws on our survey of 400 operations leaders."),
    ("headline", "Three handoff fixes from 400 ops leaders"),
    ("intro", "Which handoff breaks first as an ops team grows? We asked 400 operations leaders for the 2026 report."),
    ("headline", "The handoff that breaks first as teams grow"),
]
print()
for kind, t in NEW:
    lim = INTRO_SHOWN if kind == "intro" else HEAD_SHOWN
    print(f"{kind:8s} {len(t):3d} characters ({'fits' if len(t) <= lim else 'over'} {lim}): {t}")
