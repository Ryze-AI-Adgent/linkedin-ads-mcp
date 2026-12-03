# LinkedIn Ads budget pacing check: what to export from Campaign Manager

Menus and column names change. If a path below does not match what the user sees, ask what they see and go on from there. Sources: LinkedIn's export page, budget page and budget and bid metrics page (`links.md`).

## 1. Daily ad set export (file 1)

Campaign Manager > open the ad account > **Advertise** > set the **Time range** from the first day of the month (or of the flight) to yesterday > **Export** > report type **Ad set performance** > time breakdown **Daily** > CSV.

Columns the check uses: start date of each row, ad set ID and name, currency, Total Spent, Impressions, Clicks, Leads (Lead Gen Forms) or Conversions (website). Leave today out: its spend is not complete.

## 2. Budget settings per ad set (file 2)

Typed or as screenshots of each ad set's budget and bid section (or of the campaign, when the budget is set on the campaign). Campaign Manager's budget and bid columns (Total Budget, Daily Budget, Bid) can also be added to the ad set table (whether they appear in the CSV export is not verified for this repository).

```csv
ad_set_id,ad_set_name,budget_level,budget_type,daily_budget,lifetime_budget,schedule_start,schedule_end,bid_strategy,bid_or_cost_cap,suggested_bid_range,audience_type,forecast_audience_size,active_ads,last_edit,monthly_plan,target_curve
P2,Finance leaders - cold,ad set,daily,200,,2026-09-01,,Cost cap,90,120-160,cold,95000,4,2026-10-02,6200,even
```

- `budget_level`: `ad set`, or `campaign` when the campaign budget is shared (with or without budget optimization).
- `budget_type`: `daily`, `lifetime`, or `daily and lifetime`.
- `bid_strategy`: Maximum delivery, Cost cap or Manual bidding (LinkedIn's names). The suggested bid range is shown in the ad set's bid section for Cost cap and Manual bidding.
- `forecast_audience_size`: from the forecast panel of the ad set's targeting screen.
- `monthly_plan` and `target_curve`: the user's spending target; if missing, the skill uses the budget and an even curve and says so.

## 3. Spending target

The spend planned per ad set for this month (or the flight), its shape (even, heavier early with the split, heavier late with the split), the target cost per lead or conversion, and the date of the last edit to budget, bid, targeting or ads.
