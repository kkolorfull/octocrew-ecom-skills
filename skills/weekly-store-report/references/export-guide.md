# Export guide

Load this in Phase 1 when asking for exports or when the script doesn't recognize a
file. Platform menus get renamed; if a path below isn't where the owner finds it, search
the platform's help for the report name. Column facts with sources are in
`attribution-facts.md`.

## What to ask for, in one message

> For this week's report, please export these for the last 5 weeks (so I can compare
> with the 4-week average), and put them in one folder:
> 1. Shopify: Orders > Export > all orders in the date range, CSV
> 2. GA4: Traffic acquisition, with Date added as a dimension, downloaded as CSV
> 3. Meta Ads Manager: campaigns, broken down by Day, exported as CSV
> 4. Klaviyo: flow and campaign performance for the last 7 days, CSV
> 5. Search Console (optional): Performance > Export > Dates
>
> Missing one is fine; Shopify is the one I need most.

Ask once. If the owner sends screenshots instead, read the numbers off them and say the
report is from screenshots.

## How the script recognizes a file

Detection runs on lowercased column headers, in this order. The first match wins.

| Source | Recognized when the headers include | Date column used |
|---|---|---|
| Shopify orders | `name`, `created at`, `total` and any `lineitem ...` column | `created at` |
| Meta Ads | a column containing `amount spent` | `day`, `date` or `reporting starts` |
| Klaviyo | a flow, campaign or message name column, and a column containing `recipients` or `placed order` | `day`, `date`, `send time` or `send date` |
| Search Console | `clicks`, `impressions`, and `position` or `ctr` | `date` |
| Shopify sales report | `orders` and `total sales`, `net sales` or `gross sales` | `day`, `date`, `week` or `month` |
| GA4 | `sessions` | `date` (YYYYMMDD is fine) |

It skips a BOM, the `#` comment lines GA4 puts above the table, and any second table
after a blank line. Currency symbols, thousands separators and percent signs are
stripped from numbers.

If a file comes back "not recognized", read its headers and map it by hand. Common
causes: an export from a different report (GA4 "Pages and screens" has no sessions
column in some setups), a Meta export without the spend column selected, a spreadsheet
saved with extra title rows.

## Things that make numbers wrong

- **Different date ranges** across files. The report compares like with like; check the
  first and last date of each file in the script output.
- **Time zones.** Shopify uses the store's time zone; Meta uses the ad account's; GA4 the
  property's. A mismatch moves orders across the midnight line. Small effect on weekly
  totals, larger on daily.
- **Currency.** Meta reports in the ad account currency; Shopify in the store currency.
  If they differ, MER is meaningless until converted. Ask.
- **Undated exports** (common for Klaviyo flow reports): the script shows totals and
  warns that blended numbers assume the export covers exactly this week.
- **Canceled and test orders.** The script drops orders with a `Canceled at` date. Test
  orders (tagged or with $0 totals) need a manual look.
- **New vs returning** from an orders export only knows customers inside the export's
  date range. Five weeks of orders will call some long-time customers "new". For a
  truer split, export 12 months of orders, or use Shopify's own customer reports.

## Reading the blended numbers

- **Shopify revenue** in the script is the order Total: it includes shipping and tax,
  is counted before refunds, and leaves canceled orders out. Shopify's own "net sales"
  will be lower. Say which one the report uses.
- **store_conversion_rate** is Shopify orders / GA4 sessions. GA4's own
  `key_event_rate` counts every key event the property tracks, which may not be only
  purchases.
- **MER** (store revenue / ad spend): the store's view of paid efficiency. With only
  Meta spend in the folder, MER covers Meta only; say so if Google or TikTok ads also
  run.
- **meta_spend_per_new_customer**: Meta spend divided by all new customer orders, paid
  or not. It understates blended CAC when other channels also spend, and understates
  Meta's own cost per customer when many new customers came from search or referrals.
  Read it as a floor, and watch its trend rather than its level.
- **meta_claimed_share, email_claimed_share**: what each platform claims as a share of
  store revenue. When they add up past 100%, the same orders are claimed twice. That's
  expected; report it, don't fix it.
