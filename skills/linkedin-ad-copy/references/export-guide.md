# LinkedIn Ads copy: what to export from Campaign Manager

Menus and column names change. If a path below does not match what the user sees, ask what they see and go on from there. Sources: LinkedIn's export page and single image ad specs (`links.md`).

## Ad performance export

Campaign Manager > open the ad account > **Advertise** > set the **Time range** to the last 30 days (90 if most ads have fewer than 1,000 impressions) > **Export** > report type **Ad performance** > time breakdown **All** > CSV.

Columns the skill uses: account, currency, start and end date, ad set ID and name, ad ID, Total Spent, Impressions, Clicks, and Leads (Lead Gen Forms) or Conversions (website).

**Not verified for this repository:** whether the CSV export carries the introductory text and headline of each ad. If it does not, paste them per ad ID:

```csv
Ad Set ID,Ad ID,Introductory Text,Headline
C1,A1,"Most ops teams lose 6 hours a week to manual handoffs. ...","Where ops teams lose 6 hours a week: 2026 report"
```

Screenshots of the ads in Campaign Manager also work; the skill then counts characters from the text it reads and says so.

## Character figures (single image ads)

| Field | Shown without truncation | Maximum |
|---|---|---|
| Introductory text | 150 characters | 3,000 |
| Headline | 70 characters | 200 |
| Description (small image or LinkedIn Audience Network only) | 100 characters | 300 |

Characters include spaces, emojis and punctuation. Other formats (video, carousel, document ads) have their own specs: this skill has no checked limits for them; use the counter in the Campaign Manager ad editor.
