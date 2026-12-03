# LinkedIn Ads fatigue check: what to export from Campaign Manager

Menus and column names change. If a path below does not match what the user sees, ask what they see and go on from there. Source: LinkedIn's export page and delivery-metrics page (`links.md`).

## Why three exports

Campaign Manager exports with the time breakdowns Daily, Monthly or All. Reach counts unique member accounts, so it cannot be added across days or weeks. Each window the check needs is therefore its own export with time breakdown **All**:

| File | Date range | Time breakdown |
|---|---|---|
| Baseline week | the first full week (Monday to Sunday) after the ad set started or after its last big edit | All |
| Latest week | the latest full week | All |
| Last 30 days | the 30 days ending with the latest week | All |

## How to export

Campaign Manager > open the ad account > **Advertise** > set the **Time range** > **Export** > report type **Ad set performance** > time breakdown **All** > CSV. Choose a column set with delivery metrics or export all columns.

## Columns the check uses

Start date, end date, account, currency, ad set ID and name, Total Spent, Impressions, Clicks, Leads or Conversions, and the delivery metrics **Reach**, **Average Frequency** and **Audience Penetration**.

**Not verified for this repository:** that the CSV export carries the delivery metrics under exactly these names. LinkedIn's delivery-metrics page defines them and says audience penetration is not available for monthly breakdowns in CSV exports, is shown only for audiences of 300 or more, and covers up to 92 days within the last six months. If the columns are missing, the skill reads a CTR-only signal and says so.

LinkedIn calls these numbers modelled and recommends using them directionally, not for historical comparisons. The skill compares two recent weeks of the same ad set and labels every call accordingly.

## Settings (optional, typed or screenshots)

```csv
ad_set_id,ad_set_name,audience_type,forecast_audience_size,objective,audience_expansion,audience_network,active_ads,oldest_active_ad_start,ad_set_start,last_edit
F1,Ops leaders - cold,cold,120000,Lead generation,On,Off,2,2026-06-15,2026-06-15,2026-09-03
```

The forecast audience size is on the ad set's targeting screen (forecast panel). Audience Expansion and Audience Network are in the ad set's audience and placement settings.
