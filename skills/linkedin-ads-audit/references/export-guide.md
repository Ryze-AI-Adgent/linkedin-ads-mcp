# LinkedIn Ads audit: what to export from Campaign Manager

Give the user only the rows they need. Menus and column names change; if a path below does not match what the user sees, ask them what they see and go on from there. Source: LinkedIn's help on exporting reports (https://www.linkedin.com/help/lms/answer/a441785/export-reports-in-campaign-manager).

## 1. How to export

In Campaign Manager: open the ad account, click **Advertise**, set the **Time range** to cover both periods, click **Export**, choose the **Report type** and the **Time breakdown**, then export as CSV.

For lead campaigns, use the **Conversions and Leads** column view or export all columns, so that **Leads** and **Lead Form Opens** are included.

## 2. Files

| File | Report type | Time breakdown | Columns the audit uses | Needed to start? |
|---|---|---|---|---|
| Ad set results | Ad set performance | Daily (weekly sums are fine) | Start date, end date, account, currency, ad set ID and name, Total Spent, Impressions, Clicks if present, Lead Form Opens, Leads | yes |
| Ads | Ad performance | All | Ad ID, ad set ID, the same metrics | no |
| Audience Network | Audience Network ad set performance | All | Ad set ID, the same metrics | only if Audience Network is on |
| Who you reached | Professional Demographics, one facet at a time (job function, seniority, company size, industry) | not offered | Facet value, Impressions, Clicks, Leads | no |

Definitions (LinkedIn's help on conversion and lead metrics, https://www.linkedin.com/help/linkedin/answer/a420212/conversions-and-leads-metrics-in-campaign-manager-definitions): form completion rate = Leads / Lead Form Opens; cost per lead = Total Spent / Leads.

## 3. CRM counts (optional, for cost per qualified lead)

One row per ad set and lead-created period. Counts only: no names, emails or phone numbers.

```csv
ad_set_id,cohort_start,cohort_end,follow_up_days,platform_leads,matched_leads,qualified_leads,opportunities,unmatched_leads
L1,2026-09-21,2026-10-04,21,60,50,10,4,10
```

- `platform_leads`: leads Campaign Manager shows for that ad set and those dates.
- `matched_leads`: how many of them the CRM can find (by email or lead ID, joined on the user's side).
- `qualified_leads`, `opportunities`: of the matched leads, how many sales qualified and how many became opportunities.
- `follow_up_days`: how many days sales had for the youngest lead in the period.

## 4. Professional Demographics

LinkedIn says these numbers are approximate and hides segments without enough data (https://www.linkedin.com/help/lms/answer/a424171). Export one facet per file, for the same ad sets and dates in both periods.
