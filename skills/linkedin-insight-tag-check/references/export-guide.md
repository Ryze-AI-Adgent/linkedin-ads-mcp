# LinkedIn Insight Tag check: what to collect

Menus change. Newer accounts show **Data** in the left menu of Campaign Manager, older ones **Analyze**. If a path below does not match what the user sees, ask what they see and go on from there.

## 1. Page check (the user does this in their browser)

For each page that matters (home page, main landing pages, every thank-you page, every page a conversion rule points to):

1. Open the page in a normal browser window, with the consent banner accepted.
2. Open developer tools > **Network**, type `ads.linkedin.com` in the filter, reload.
3. Write down: does a request to `px.ads.linkedin.com/collect` appear, and with which status (LinkedIn's troubleshooting page says 302); is the script from `snap.licdn.com` loaded.
4. In the **Console**, type `window._linkedin_data_partner_ids` and write down the Partner IDs. More than one ID, or an ID that is not the account's, is a finding.
5. On a single-page app (the address changes without a reload), note whether the site calls `lintrk('track')` on route changes.

A table like this is enough:

```csv
page,insight_tag_script_loaded,collect_request_status,partner_ids_found,notes
/,yes,302,1234567,
/product-tour,no,none,,
```

## 2. Conversion tracking screenshot

Analyze (or Data) > **Conversion tracking**: one screenshot of the list (name, status) and one of each rule's settings: source (Insight Tag, Conversions API, ...), detection (page load or event-specific), URL match type and value, conversion ID for event-specific rules, and the attached ad sets. A typed table with the same fields is fine.

The Partner ID: Data > Signals Manager > Insight Tag (older accounts: Analyze > Insight Tag).

## 3. Conversions export

Campaign Manager > **Advertise** > set the time range > **Export** > report type **Ad set performance**, time breakdown **All**, with the conversion columns, so that every row shows spend, clicks and conversions. LinkedIn's export page lists Daily, Monthly and All as time breakdowns. The exact column names for conversions per rule are not verified for this repository: if the export has only a total Conversions column, ask for a screenshot of the ad set's conversions per rule instead.

## 4. Real counts (only when LinkedIn shows too many)

From the form tool, booking tool or CRM: counts per ad set or per day for the same dates. Counts only, no names or emails.
