#!/usr/bin/env python3
"""Recomputes every number in expected.md from the sample exports. Standard library only.

Run from the repository root:
    python tests/linkedin-ads-audit/expected.py

Prints the numbers and exits 1 if any differs from the value written in expected.md.
"""
import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
INPUT = os.path.join(HERE, "input")
TARGET_CPL = 20.0
TARGET_CQL = 40.0
SPLIT = "2026-09-21"  # first day of the later period


def load():
    ads = list(csv.DictReader(open(os.path.join(INPUT, "campaign-manager-ad-sets.csv"), encoding="utf-8")))
    crm = list(csv.DictReader(open(os.path.join(INPUT, "crm-counts.csv"), encoding="utf-8")))
    return ads, crm


def period(date):
    return "B" if date >= SPLIT else "A"


def main():
    ads, crm = load()
    sums = {}
    for r in ads:
        k = (r["Ad Set ID"], period(r["Start Date (in UTC)"]))
        s = sums.setdefault(k, {"name": r["Ad Set Name"], "spend": 0.0, "impr": 0, "opens": 0, "leads": 0})
        s["spend"] += float(r["Total Spent"])
        s["impr"] += int(r["Impressions"])
        s["opens"] += int(r["Lead Form Opens"])
        s["leads"] += int(r["Leads"])
    q = {(r["ad_set_id"], period(r["cohort_start"])): r for r in crm}

    got = {}
    for p in "AB":
        spend = sum(v["spend"] for (a, pp), v in sums.items() if pp == p)
        leads = sum(v["leads"] for (a, pp), v in sums.items() if pp == p)
        opens = sum(v["opens"] for (a, pp), v in sums.items() if pp == p)
        impr = sum(v["impr"] for (a, pp), v in sums.items() if pp == p)
        got[f"total_spend_{p}"] = round(spend, 2)
        got[f"total_leads_{p}"] = leads
        got[f"total_impressions_{p}"] = impr
        got[f"total_opens_{p}"] = opens
        got[f"cpl_{p}"] = round(spend / leads, 2)
        got[f"completion_{p}"] = round(100 * leads / opens, 1)

    print("Ad set, period B (21 Sep to 4 Oct 2026):")
    for a in ["L1", "L2", "L3", "L4", "L5", "L6"]:
        s = sums[(a, "B")]
        c = q[(a, "B")]
        ql, ml, pl = int(c["qualified_leads"]), int(c["matched_leads"]), int(c["platform_leads"])
        cpl = s["spend"] / s["leads"] if s["leads"] else None
        cql = s["spend"] / ql if ql else None
        cov = ml / pl if pl else None
        got[f"{a}_spend_B"] = round(s["spend"], 2)
        got[f"{a}_leads_B"] = s["leads"]
        got[f"{a}_cpl_B"] = round(cpl, 2) if cpl else None
        got[f"{a}_cql_B"] = round(cql, 2) if cql else None
        got[f"{a}_coverage_B"] = round(100 * cov, 1) if cov is not None else None
        got[f"{a}_gate_B"] = bool(ml >= 20 and cov is not None and cov >= 0.70)
        print(f"  {a} {s['name']:<17} spend {s['spend']:7.2f} leads {s['leads']:3d} "
              f"CPL {cpl if cpl is None else round(cpl, 2)} qualified {ql} CQL {cql if cql is None else round(cql, 2)} "
              f"matched {ml}/{pl} gate {got[f'{a}_gate_B']}")

    # L3 form completion, two-proportion check with a pooled standard error
    a, b = sums[("L3", "A")], sums[("L3", "B")]
    p1, p2 = a["leads"] / a["opens"], b["leads"] / b["opens"]
    pool = (a["leads"] + b["leads"]) / (a["opens"] + b["opens"])
    se = math.sqrt(pool * (1 - pool) * (1 / a["opens"] + 1 / b["opens"]))
    got["L3_completion_A"] = round(100 * p1, 1)
    got["L3_completion_B"] = round(100 * p2, 1)
    got["L3_z"] = round((p1 - p2) / se, 2)

    # L4 zero leads: expected at target and Poisson chance of zero
    exp = sums[("L4", "B")]["spend"] / TARGET_CPL
    got["L4_expected_B"] = round(exp, 2)
    got["L4_p_zero_pct"] = round(100 * math.exp(-exp), 2)

    # Unmatched-lead scenarios for the L1 against L2 comparison
    for ad in ("L1", "L2"):
        c = q[(ad, "B")]
        ml, ql, um = int(c["matched_leads"]), int(c["qualified_leads"]), int(c["unmatched_leads"])
        rate = ql / ml
        spend = sums[(ad, "B")]["spend"]
        for i, r in ((1, rate), (2, min(1.0, 2 * rate))):
            got[f"{ad}_cql_scenario{i}"] = round(spend / (ql + um * r), 2)
        got[f"{ad}_qualified_rate"] = round(100 * rate, 1)

    for k, v in got.items():
        print(f"{k} = {v}")

    want = {
        "total_spend_A": 2180.0, "total_spend_B": 2180.0, "total_leads_A": 218, "total_leads_B": 168,
        "cpl_A": 10.0, "cpl_B": 12.98, "completion_A": 26.3, "completion_B": 20.2,
        "total_opens_A": 830, "total_opens_B": 830, "total_impressions_A": 88200, "total_impressions_B": 88200,
        "L1_cpl_B": 10.0, "L2_cpl_B": 18.0, "L1_cql_B": 60.0, "L2_cql_B": 30.0, "L3_cql_B": 20.0,
        "L1_coverage_B": 83.3, "L2_coverage_B": 90.0, "L5_gate_B": False, "L6_gate_B": False,
        "L1_gate_B": True, "L2_gate_B": True,
        "L3_completion_A": 40.0, "L3_completion_B": 20.0, "L3_z": 4.36,
        "L4_expected_B": 4.5, "L4_p_zero_pct": 1.11,
        "L1_cql_scenario1": 50.0, "L1_cql_scenario2": 42.86, "L2_cql_scenario1": 27.0, "L2_cql_scenario2": 25.71,
    }
    bad = [k for k, v in want.items() if got.get(k) != v]
    if bad:
        for k in bad:
            print(f"MISMATCH {k}: computed {got.get(k)}, expected.md says {want[k]}")
        return 1
    print("OK: all numbers in expected.md match the sample data")
    return 0


if __name__ == "__main__":
    sys.exit(main())
