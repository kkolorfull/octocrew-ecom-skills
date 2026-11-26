last-verified: 2026-11-26 · ttl-days: 90 · refresh: fetch help.klaviyo.com/hc/en-us/articles/1260804504250 (Klaviyo message attribution) and help.klaviyo.com/hc/en-us/articles/115005248128; search "Meta ads default attribution setting 7-day click 1-day view" and check Meta Business Help Center "About attribution settings"; search "Meta Ads Insights API 7-day view 28-day view removed January 2026"; fetch help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders; fetch help.klaviyo.com/hc/en-us/articles/4416791883163

# Attribution and export facts

Load this in Phase 2 of `weekly-store-report`, when reconciling channel claims with
store revenue. Each fact carries its source and the date checked. Where only secondary
sources were found, it says so.

## Why channel numbers don't add up

Every platform credits an order to itself when its own rule is met inside its own
window. The rules overlap, so one order is often claimed two or three times. The store's
order count (Shopify) is the only number nobody double counts.

## Klaviyo

Sources: Klaviyo Help Center, "Understanding Klaviyo message attribution"
(help.klaviyo.com/hc/en-us/articles/1260804504250) and "Understanding message conversion
tracking" (help.klaviyo.com/hc/en-us/articles/115005248128), read via search 2026-11-26.

- **Default lookback windows for new accounts: 5 days for email clicks and 5 days for
  email opens;** 5 days for SMS; 24 hours for push. Accounts created before 9 October
  2024 may still have older defaults (one copy of the article says 24 hours for SMS
  clicks for those accounts; secondary source).
- **Model: last touch.** The last eligible message interaction before the order gets
  the credit.
- Windows can be changed per channel and interaction in Settings > Attribution. Ask
  the owner what theirs are before comparing weeks across a settings change.
- Apple Privacy opens and bot clicks can be excluded from attribution (optional
  settings; Klaviyo Academy, read via search 2026-11-26).

What follows: with open-based attribution on, an order from someone whose iPhone
preloaded an email in the last 5 days can be credited to that email, even if they
bought from an ad. Treat email-attributed revenue as an upper bound.

## Apple Mail Privacy Protection

Source: Klaviyo Help Center, "How to identify iOS 15 Mail Privacy Protection opens"
(help.klaviyo.com/hc/en-us/articles/4416791883163), fetched 2026-11-26.

- Since iOS 15 (September 2021), devices with MPP on preload images in incoming mail,
  which registers opens whether or not the person read the email.
- Klaviyo marks these opens with the Apple Privacy Open property.
- Open rates are inflated; clicks and orders are not.

## Meta Ads

Sources: Jon Loomer Digital, "Meta Ads Attribution Setting: A Complete Guide" and "How
Meta Ads Attribution Works in 2026" (jonloomer.com), read via search 2026-11-26.
Secondary sources; check the Meta Business Help Center wording before quoting.

- **Default attribution setting: 7-day click and 1-day view** (plus a 1-day engaged
  view for video). A purchase counts for the ad if it happens within 7 days of a click or
  1 day of a view.
- The setting is chosen per ad set; check what the account uses before comparing.
- **From 12 January 2026, the Ads Insights API no longer returns 7-day view and 28-day
  view windows;** 1-day click, 7-day click, 28-day click, 1-day view and 1-day engaged
  view remain.

What follows: a view-through purchase (saw an ad yesterday, bought from an email today)
is claimed by both Meta and Klaviyo. Compare 7-day click only against 7-day click with
view, to see how much of Meta's claim rests on views.

## GA4

No attribution defaults verified for this pack. GA4 reports by session channel are
closer to last click than the ad platforms. Use it for the channel mix and landing
pages, not as the revenue total. If GA4 revenue differs from Shopify by more than a few
percent, suspect tracking (consent mode, ad blockers, a missing purchase tag) before
trusting either channel split.

## Shopify orders export

Source: Shopify Help Center, "Exporting orders"
(help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders), fetched
2026-11-26.

- Columns include Name, Email, Financial Status, Paid at, Fulfillment Status, Accepts
  Marketing, Currency, Subtotal, Shipping, Taxes, Total, Discount Code, Discount Amount,
  Created at, Lineitem quantity, Lineitem name, Lineitem price, Refunded Amount,
  Canceled at, Source, Tags, among others.
- Orders with several line items take several rows; Shopify says many fields are left
  blank on the additional rows. `summarize_exports.py` counts an order once by its Name
  and takes order-level fields from the first row that has them.
