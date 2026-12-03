"""Compare documented main conversions with spend at the supplied target cost."""

import argparse
import csv
import json
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation

def read_rows(path, required):
    with open(path, newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source, strict=True)
        headers = reader.fieldnames or []
        missing = sorted(set(required) - set(headers))
        if missing:
            raise ValueError(f"{path}: missing columns: {', '.join(missing)}")
        if len(set(headers)) != len(headers):
            raise ValueError(f"{path}: duplicate columns")
        rows = []
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{path}:{reader.line_num}: row width differs from header")
            rows.append({key: value.strip() for key, value in row.items()})
        if not rows:
            raise ValueError(f"{path}: no data rows")
        return rows


def unique(rows, key):
    indexed = {}
    for row in rows:
        value = row[key]
        if not value or value in indexed:
            raise ValueError(f"expected a distinct non-empty {key}: {value!r}")
        indexed[value] = row
    return indexed


def number(value, field):
    try:
        result = Decimal(value)
    except InvalidOperation as error:
        raise ValueError(f"{field} must be a non-negative number") from error
    if not result.is_finite() or result < 0:
        raise ValueError(f"{field} must be a non-negative number")
    return result


def compare(report_path, targets_path, rules_path):
    target_fields = ("ad_set_id", "main_conversion", "target_cost_per_conversion")
    rule_fields = ("conversion_name", "ad_sets_attached")
    targets = unique(read_rows(targets_path, target_fields), "ad_set_id")
    rules = unique(read_rows(rules_path, rule_fields), "conversion_name")

    scope_fields = ("Start Date (in UTC)", "End Date (in UTC)", "Currency")
    report_fields = (*scope_fields, "Ad Set ID", "Conversion Name", "Total Spent", "Conversions")
    report = read_rows(report_path, report_fields)
    account_field = "Account ID" if "Account ID" in report[0] else "Account Name"
    if account_field not in report[0]:
        raise ValueError(f"{report_path}: missing columns: Account ID or Account Name")
    accounts = {row[account_field] for row in report}
    if len(accounts) != 1 or "" in accounts:
        raise ValueError(f"report must cover one non-empty {account_field}")
    scopes = {tuple(row[key] for key in scope_fields) for row in report}
    if len(scopes) != 1 or not all(next(iter(scopes))):
        raise ValueError("report must cover one date window and one currency")
    start, end, currency = next(iter(scopes))
    if date.fromisoformat(start) > date.fromisoformat(end):
        raise ValueError("report dates are reversed")
    grouped = defaultdict(list)
    for row in report:
        grouped[row["Ad Set ID"]].append(row)

    summaries = []
    for ad_set, target in targets.items():
        name = target["main_conversion"]
        target_cost = number(target["target_cost_per_conversion"], f"{ad_set} target cost")
        if not name or not target_cost:
            raise ValueError(f"{ad_set} needs a main conversion and a positive target cost")
        if not grouped[ad_set]:
            raise ValueError(f"{ad_set} has no report rows; supply an explicit report")
        rows = unique(grouped[ad_set], "Conversion Name")
        spends = {number(row["Total Spent"], f"{ad_set} spend") for row in rows.values()}
        if len(spends) != 1:
            raise ValueError(f"{ad_set} spend conflicts across conversion rows")
        spend = spends.pop()
        attached = None
        if name in rules:
            attached = ad_set in {value.strip() for value in rules[name]["ad_sets_attached"].split(";")}
        reported = None
        if name in rows and rows[name]["Conversions"]:
            reported = format(number(rows[name]["Conversions"], f"{ad_set} conversions"), "f")
        summaries.append({
            "ad_set": ad_set, "main_conversion": name, "spend": format(spend, ".2f"),
            "expected_at_target": format(spend / target_cost, ".2f"), "reported": reported,
            "rule_attached": attached,
        })
    return {"start_date_utc": start, "end_date_utc": end, "currency": currency, "ad_sets": summaries}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report")
    parser.add_argument("targets")
    parser.add_argument("rules")
    args = parser.parse_args()
    try:
        result = compare(args.report, args.targets, args.rules)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
