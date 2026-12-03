"""Recomputes the numbers in tests/linkedin-insight-tag-check/expected.md from input/.

Run from the repository root:  python tests/linkedin-insight-tag-check/expected.py
Standard library only. Rules: skills/linkedin-insight-tag-check/SKILL.md, Steps 3 and 4.
"""
import csv
import math
import os

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "input")
ACCOUNT_PARTNER_ID = "1234567"  # from the prompt (Signals Manager)


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    conv = read("conversions-by-ad-set.csv")
    rules = {r["conversion_name"]: r for r in read("conversion-rules.csv")}
    pages = read("page-check.csv")
    targets = read("targets-and-site-counts.csv")

    print("== Step 3: tag on the pages (L1, L2, L7, L8)")
    for p in pages:
        ids = [x.strip() for x in p["partner_ids_found"].split(";") if x.strip()]
        issues = []
        if p["insight_tag_script_loaded"] != "yes":
            issues.append("L1 no Insight Tag")
        if any(i != ACCOUNT_PARTNER_ID for i in ids):
            issues.append("L2/L7 second Partner ID " + ", ".join(i for i in ids if i != ACCOUNT_PARTNER_ID))
        if len(ids) > 1:
            issues.append(f"L7 {len(ids)} tags on one page")
        if "single-page app" in p["notes"] and "no lintrk" in p["notes"]:
            issues.append("L8 route change not tracked")
        print(f"{p['page']}: {'; '.join(issues) or 'ok'}")

    print("== Step 4: expected against reported, per ad set and main conversion")
    for t in targets:
        aid, goal, target = t["ad_set_id"], t["main_conversion"], float(t["target_cost_per_conversion"])
        spend = next(float(r["Total Spent"]) for r in conv if r["Ad Set ID"] == aid)
        reported_rows = [int(r["Conversions"]) for r in conv
                         if r["Ad Set ID"] == aid and r["Conversion Name"] == goal]
        # The sample prompt separately reports zero guide downloads account-wide.
        got = sum(reported_rows) if reported_rows else 0
        reported = f"{got} reported" if reported_rows else "no rule row, zero in sample prompt"
        expected = spend / target
        rule = rules[goal]
        attached = [x.strip() for x in rule["ad_sets_attached"].split(";") if x.strip()]
        flag = "check L4 then L3" if expected >= 3 and got == 0 else ("review" if expected >= 1 and got == 0 else "ok")
        print(f"{aid} {goal}: spend {spend:,.2f} USD / {target:.0f} USD = {expected:.1f} expected, {reported}, "
              f"chance of 0 by luck {math.exp(-expected):.6f} -> {flag}")
        print(f"   L4 attached to {aid}: {aid in attached}; L3 match type: {rule['url_match'] or 'n/a (event)'}"
              f" {rule['url_value']}")

    print("== L6: overlapping rules")
    for t in targets:
        aid = t["ad_set_id"]
        page = sum(int(r["Conversions"]) for r in conv if r["Ad Set ID"] == aid and r["Conversion Name"] == "Contact form (page)")
        event = sum(int(r["Conversions"]) for r in conv if r["Ad Set ID"] == aid and r["Conversion Name"] == "Contact form (event)")
        real = int(t["contact_forms_in_form_tool"])
        print(f"{aid}: contact page rule {page} + event rule {event} = {page + event} in LinkedIn; form tool {real}")
    total = sum(int(r["Conversions"]) for r in conv)
    print(f"All conversions LinkedIn reports in the period: {total}; demo and guide conversions: 0")


if __name__ == "__main__":
    main()
