"""Recomputes every number in tests/linkedin-ads-fatigue/expected.md from input/ (and input-no-reach/).

Run from the repository root:  python tests/linkedin-ads-fatigue/expected.py
Standard library only. The rules are the ones in skills/linkedin-ads-fatigue/SKILL.md, Step 4.
"""
import csv
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))

MIN_CLICKS = 10          # rule of thumb: clicks on each side before a CTR test
Z_REAL = 2.0             # about 2 standard errors
FREQ_UP = 0.20           # average frequency up 20% or more
SATURATED = 35.0         # 30-day audience penetration, percent (playbook rule of thumb)
RAISE_BELOW = 25.0       # penetration under 25%: room to raise budget


def num(x):
    x = (x or "").strip().replace(",", "")
    if not x:
        return None
    return float(x.rstrip("%"))


def rows(folder, name):
    path = os.path.join(HERE, folder, name)
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        return {r["Ad Set ID"] if "Ad Set ID" in r else r["ad_set_id"]: r for r in csv.DictReader(f)}


def z_two_props(x1, n1, x2, n2):
    p = (x1 + x2) / (n1 + n2)
    se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    return (x1 / n1 - x2 / n2) / se


def verdict(b, l, m30):
    out = {}
    cb, cl = num(b["Clicks"]), num(l["Clicks"])
    ib, il = num(b["Impressions"]), num(l["Impressions"])
    out["ctr"] = (cb / ib * 100, cl / il * 100)
    if cb < MIN_CLICKS or cl < MIN_CLICKS:
        out["verdict"] = "not enough data yet"
        out["why"] = f"clicks {cb:.0f} and {cl:.0f}, need at least {MIN_CLICKS} on each side"
        return out
    z = z_two_props(cb, ib, cl, il)
    out["z"] = z
    ctr_drop = z >= Z_REAL
    fb, fl = num(b.get("Average Frequency")), num(l.get("Average Frequency"))
    pen = num(m30.get("Audience Penetration")) if m30 else None
    out["pen30"] = pen
    if fb is None or fl is None:
        out["verdict"] = "Rotate-creative (provisional, CTR only)" if ctr_drop else "Hold"
        out["why"] = f"z = {z:.2f}; no reach or frequency columns, so creative and audience cannot be told apart"
        return out
    fchg = fl / fb - 1
    out["freq"] = (fb, fl, fchg)
    freq_up = fchg >= FREQ_UP
    if pen is not None:
        exhausted = pen >= SATURATED
    else:
        sb, sl = num(b["Total Spent"]), num(l["Total Spent"])
        rb, rl = num(b["Reach"]), num(l["Reach"])
        exhausted = (sl / sb - 1) >= 0.10 and (rl / rb - 1) < 0.05
    if freq_up and exhausted:
        out["verdict"] = "Widen-audience"
    elif ctr_drop and freq_up:
        out["verdict"] = "Rotate-creative"
    else:
        out["verdict"] = "Hold"
    out["why"] = f"z = {z:.2f}, frequency {fb:.2f} -> {fl:.2f} ({fchg:+.1%}), 30-day penetration {pen}%"
    return out


def results_line(b, l):
    key = "Leads" if num(b.get("Leads")) is not None else "Conversions"
    rb, rl = num(b[key]), num(l[key])
    cb, cl = num(b["Clicks"]), num(l["Clicks"])
    sb, sl = num(b["Total Spent"]), num(l["Total Spent"])
    cpr = (sb / rb if rb else None, sl / rl if rl else None)
    return key, rb, rl, rb / cb * 100, rl / cl * 100, cpr


def main():
    for folder in ("input", "input-no-reach"):
        base = rows(folder, "adsets-baseline-week.csv")
        last = rows(folder, "adsets-latest-week.csv")
        m30 = rows(folder, "adsets-30-days.csv")
        sets = rows(folder, "adset-settings.csv")
        print(f"== {folder}")
        for k in sorted(base):
            b, l = base[k], last[k]
            v = verdict(b, l, m30.get(k))
            key, rb, rl, crb, crl, cpr = results_line(b, l)
            print(f"{k} {b['Ad Set Name']}: {v['verdict']}  |  CTR {v['ctr'][0]:.2f}% -> {v['ctr'][1]:.2f}%  |  {v['why']}")
            cpr_txt = " -> ".join("n/a" if c is None else f"{c:.2f} USD" for c in cpr)
            print(f"   {key} {rb:.0f} -> {rl:.0f}; per click {crb:.2f}% -> {crl:.2f}%; cost per result {cpr_txt}")
            if key == "Conversions" and rb:
                expected = num(l["Clicks"]) * rb / num(b["Clicks"])
                print(f"   conversions expected at the baseline rate: {expected:.1f}; got {rl:.0f}"
                      f"; chance of {rl:.0f} or fewer under Poisson: "
                      f"{sum(math.exp(-expected) * expected ** i / math.factorial(i) for i in range(int(rl) + 1)):.5f}")
            if k in sets:
                s = sets[k]
                notes = []
                if s["audience_expansion"] == "On":
                    notes.append("Audience Expansion on")
                if s["audience_network"] == "On":
                    notes.append("Audience Network on")
                if int(s["active_ads"]) < 4:
                    notes.append(f"{s['active_ads']} active ads (<4)")
                if rl < 10:
                    notes.append(f"{rl:.0f} results in the latest week (<~10)")
                y, mth, d = (int(x) for x in s["oldest_active_ad_start"].split("-"))
                months = (2026 - y) * 12 + (10 - mth) + (18 - d) / 30
                if months >= 3:
                    notes.append(f"oldest active ad about {months:.1f} months old")
                size = int(s["forecast_audience_size"])
                if s["audience_type"] == "cold" and not 50000 <= size <= 300000:
                    notes.append(f"cold audience {size} outside 50K-300K")
                if s["audience_type"] == "company list" and size < 15000:
                    notes.append(f"audience {size} below ~15K")
                if s["audience_type"] == "retargeting" and size < 300:
                    notes.append("retargeting audience under ~300")
                pen = v.get("pen30")
                if pen is not None:
                    band = "room to raise budget" if pen < RAISE_BELOW else ("hold budget" if pen < SATURATED else "widen, not deepen")
                    notes.append(f"30-day penetration {pen}% -> {band}")
                print("   checks: " + "; ".join(notes))


if __name__ == "__main__":
    main()
