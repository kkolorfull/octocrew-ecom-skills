last-verified: 2026-11-26 · ttl-days: 90 · refresh: read developers.google.com/search/docs/appearance/structured-data/merchant-listing, .../structured-data/product-snippet, .../appearance/title-link, .../appearance/snippet, developers.google.com/search/updates (structured data entries since last-verified), support.google.com/merchants/answer/7052112 (product data specification)

# Product data facts: schema, titles, Merchant Center

Load before naming a schema, title or feed problem as a fault. Read from Google's pages
on 2026-11-26.

## Product structured data (Google Search Central)

Google has two kinds. **Merchant listings** are for pages where the shopper can buy from
you; **product snippets** are for pages that review or describe without selling. A store's
product pages want merchant listing markup, which also qualifies them for snippets.

Merchant listings, required:
- `Product.name`, `Product.image`, `Product.offers`.
- `offers` must be an `Offer`, not an `AggregateOffer` (the merchant must be the seller).
- `Offer.price` (greater than zero) and `Offer.priceCurrency` (ISO 4217), directly or via
  `priceSpecification`.
- If `shippingDetails` is used, it needs `deliveryTime`, `shippingDestination` and
  `shippingRate`.

Merchant listings, recommended: `aggregateRating`, `review`, `brand.name`, a GTIN (or
`isbn`), `description` (Google calls it strongly recommended), `sku`, `mpn`, `color`,
`material`, `size`, `category`; on the offer `availability`, `itemCondition`,
`hasMerchantReturnPolicy`, `shippingDetails`, and sale dates (`priceValidUntil`,
`validFrom`, `validThrough`).

Shipping and return policies: Google recommends one store-wide return policy and one
shipping policy in `Organization` markup; offer-level policies override them. Merchant
Center and Search Console settings take precedence over markup. So "no
`hasMerchantReturnPolicy` on the offer" is not a fault if the Organization markup or
Merchant Center carries the policy. Check before flagging.

Product snippets, required: `name`, plus one of `review`, `aggregateRating` or `offers`.

Recent changes from the Search Central changelog: merchant shipping policy markup
documented 2025-11-12; return policy and loyalty markup clarified 2025-07-11;
`Product.category` and sale price effective dates documented 2026-07-07.

## Titles and meta descriptions (Google Search Central)

- Google sets no character limit on `<title>` or meta descriptions. Both are truncated
  in results "typically to fit the device width". Front-load what matters.
- Titles should be unique per page, descriptive and concise; avoid keyword stuffing and
  boilerplate that differs by one word. Google may rewrite a title link from the H1,
  `og:title`, prominent text or anchor text when the title is missing, stale or doesn't
  match the page.
- Snippets "are primarily created from the page content itself". Google uses the meta
  description when it describes the page better. Identical descriptions across pages
  aren't helpful.

## Merchant Center product data (Google Merchant Center Help)

- Required for all products: `id`, `title`, `description`, `link`, `image_link`,
  `availability`, `price`.
- `title`: up to 150 characters. `description`: up to 5,000 characters.
- `brand`: required for new products (with exceptions for media). `gtin`: strongly
  recommended when one exists. `mpn`: required only when the product has no
  manufacturer GTIN.
- Google's generative AI guide (2026-05-15) names Merchant Center as a way to make
  products visible "in both AI responses and other Google Search results".

Shipping and returns requirements in the feed were not re-read today; check the
specification's "Shipping and returns" section before advising on them.

## Sources (read 2026-11-26)

- https://developers.google.com/search/docs/appearance/structured-data/merchant-listing
- https://developers.google.com/search/docs/appearance/structured-data/product-snippet
- https://developers.google.com/search/docs/appearance/structured-data/product
- https://developers.google.com/search/docs/appearance/title-link
- https://developers.google.com/search/docs/appearance/snippet
- https://developers.google.com/search/updates
- https://support.google.com/merchants/answer/7052112
- https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
