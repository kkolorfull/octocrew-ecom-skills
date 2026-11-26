# Store audit checks

Load in Phase 2. Each area says what good looks like, what usually goes wrong on small
stores, how to see it, and how much it tends to matter. "Weight" is the default rank
when two findings compete; the store in front of you can overrule it.

Examples use the sample stores Fernhill Coffee (whole-bean coffee subscription) and
Loom & Lane (linen bedding).

## 1. Product page, first phone screen (weight: highest)

A shopper on a phone decides in the first screen whether to keep reading. Read it at
about 390px wide, with a real or emulated phone, and write down what is visible before
any scroll.

| Must be visible | Good | Mediocre | Broken |
|---|---|---|---|
| What it is | "Ethiopia Guji, whole bean, 340 g" | "Guji" | A lifestyle photo and no name |
| Price | Price with unit or size: "$19 / 340 g" | Price, size two taps away | "From $19" with no clue what changes it |
| Delivery | "Ships within 48 hours · free over $35" | Delivery in a tab | First seen at checkout |
| Returns or guarantee | One line near the button | Footer link only | Nothing |
| Proof | "4.8 from 212 reviews" next to the title, tappable | Stars without a count | Reviews only at the bottom, or none |
| The action | One clear Add to cart, visible without scroll | Button below a long variant picker | Two competing buttons of equal weight |

Common faults: a hero image taller than the screen pushes the price below the fold;
variant pickers with ten swatches push the button down; a sticky cookie banner covers
the button; "Subscribe & save" is pre-selected and hides the one-off price.

`page_check.py` shows whether price, shipping, returns and review text exist in the
server HTML and roughly how far down. It cannot see layout. "In the HTML at 60%" usually
means below the fold; confirm on the phone before writing it down.

## 2. Home page, first phone screen (weight: high)

Good: a promise a buyer can repeat ("Coffee roasted the day it ships"), one proof point
(review count, a press line the store can back), one action that leads to products.

Mediocre: the store's category as headline ("Specialty coffee roasters"), a slider that
rotates three messages, a "Shop now" button that lands on a page of 40 products with no
guidance.

Note the headline and button text verbatim. Owners argue with paraphrase, not with quotes.

## 3. Cart (weight: high)

Go as far as the cart. Never start checkout or enter details.

- **Shipping cost surprise.** Is the shipping cost or free-shipping threshold visible in
  the cart? "Free shipping over $35" shown on the product page and missing in the cart
  is a leak. A progress line ("$9 away from free shipping") is the usual fix.
- **Express pay.** Shop Pay, Apple Pay, Google Pay or PayPal buttons in the cart or on
  the product page. Missing express pay on a phone-heavy store is a finding; their
  presence is not a finding.
- **Surprise costs.** Duties, handling fees, a subscription that auto-adds.
- **Dead ends.** A cart drawer with no checkout button visible on a phone; upsells that
  push the button off-screen.

## 4. Trust (weight: medium, high for unknown brands)

- Contact route a buyer can see (email, chat, a returns page that reads like a person
  wrote it).
- Policies that agree with each other: the product page says "30-day returns", the refund
  policy says 14. Conflicts are a finding, because one of them is false.
- Reviews: count, recency (the newest review date), and whether low-star reviews show.
  A wall of only 5-star reviews from two years ago reads as staged.
- Store-facts mismatch: if `store-facts.md` says one thing and the live site another, the
  live site wins. Name the line in `store-facts.md` that needs correcting; `/start-here`
  or the owner updates it.

## 5. Product schema (weight: medium)

Read `references/product-data-facts.md` first.

Good: one Product (or ProductGroup) node per product page with name, image, an Offer
with price, currency and availability, brand, a GTIN where one exists, and
aggregateRating that matches the visible widget.

Usual faults, in order of how often they bite:
1. No Product schema in the HTML because the review app or theme injects it with
   JavaScript, or two apps each add their own and they disagree on price or rating.
2. aggregateRating missing even though reviews show (the review app's schema setting is
   off).
3. Price in schema differs from the visible price during a sale.
4. AggregateOffer used on a single-seller page (fine for snippets, not for merchant
   listings).

Do not flag missing `hasMerchantReturnPolicy` or `shippingDetails` on the offer until
you have checked for Organization-level policy markup and asked about Merchant Center.

## 6. Titles, meta descriptions, H1 (weight: medium on catalogs over ~50 products)

Good: each product title names the product and its most-searched qualifier, then the
brand ("Stonewashed Linen Sheet Set, Queen | Loom & Lane"). Collections name the
category in shoppers' words ("Linen Duvet Covers", not "The Sleep Edit").

Faults that matter: duplicate titles across variants or collections; titles that are
only the brand; template meta descriptions repeated on every product; more than one H1
where the second one is boilerplate (seen often in themes that use H1 for the logo).
Length alone is not a fault (see the facts file).

## 7. Indexability (weight: low until it's broken, then highest)

- **noindex** on product or collection pages, from a meta tag or the X-Robots-Tag
  header. Usually a leftover from a password-protected launch or an SEO app setting.
- **robots.txt** blocking `/products/` or `/collections/` for any search crawler. Read
  `references/access-and-speed-facts.md` before calling an AI-crawler rule a problem: blocking a
  training crawler is a choice, blocking a search crawler costs answers.
- **Sitemap**: listed in robots.txt, returns 200, contains product URLs.
- **Canonical**: product pages reached through a collection URL
  (`/collections/x/products/y`) should canonicalize to `/products/y`. A canonical that
  points to the home page or to another product is a real fault.

## 8. Speed (weight: medium; high when field data says "poor" on mobile)

Use field data when it exists; lab data otherwise, and say which. Typical causes on small
stores: an uncompressed hero image or autoplay video, five or more apps each adding
scripts, a review widget and a chat widget loading before the product image.

Speed findings name the cause you can see (the hero image is 2.8 MB, say), not just the
score. An owner can act on a cause.

## 9. Merchant Center feed (weight: medium if they run Shopping ads or want free listings)

Ask whether they use Merchant Center. If yes, ask for the diagnostics page or a feed
export; you can't see it from outside. Common issues: missing GTIN or brand, price or
availability mismatch between feed and page, titles that are the same as the store's
short product names ("Guji") with nothing a searcher would type.

## Ranking the findings

Score each finding on three things, roughly:

- **Reach**: how many sessions see it (home and hero products beat a footer page).
- **Depth**: does it stop a purchase (no price visible, page noindexed) or just slow one?
- **Effort**: a theme setting or one line of copy beats a rebuild.

Top of the list: things that stop purchases on high-traffic pages and take an afternoon
to fix. Bottom: technically true but costs no one a sale ("two images missing alt text on
the About page"). Those go to the full findings file only.

When nothing is broken, say so. "The basics are in place; the next gain is copy"
is a valid audit result.
