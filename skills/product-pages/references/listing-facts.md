last-verified: 2026-11-26 · ttl-days: 90 · refresh: read developers.google.com/search/docs/appearance/title-link, developers.google.com/search/docs/appearance/snippet, developers.google.com/search/docs/appearance/structured-data/merchant-listing, support.google.com/merchants/answer/7052112, developers.google.com/search/docs/fundamentals/ai-optimization-guide

# Listing facts: titles, meta descriptions, feeds

Load before writing SEO titles, meta descriptions or feed titles, or before telling an
owner a length is "too long". Read from Google's pages on 2026-11-26.

## Page titles and meta descriptions (Google Search Central)

- Google sets no length limit on the `<title>` element or the meta description. Both are
  cut off in results "typically to fit the device width". There is no official character
  count; put the product and its main qualifier first so the cut doesn't matter.
- Titles: unique per page, descriptive, concise. Repeating words and boilerplate that
  differs by one word are the two things Google names as unhelpful.
- Google may rewrite a title link, drawing on the H1, `og:title`, prominent text and
  anchor text, when the title is missing, outdated or doesn't match the page. Our
  inference, not Google's statement: a title that matches the H1 and the product gives
  Google the least reason to rewrite it.
- Snippets "are primarily created from the page content itself". The meta description is
  used when it describes the page better. Identical descriptions across pages aren't
  helpful. So the product description itself is the main snippet source; the meta is a
  second chance, not the only one.

## Product markup and descriptions

- Google's merchant listing markup calls `description` strongly recommended and lists
  `color`, `material`, `size` and `category` as recommended. The facts you write into the
  description should match these fields: Google's AI features page says structured data
  should match the visible text.
- Google's generative AI guide (2026-05-15) says there is no special markup for AI
  features, recommends original content written from first-hand knowledge, and names
  Merchant Center feeds as a way to make products visible in AI responses.

## Merchant Center feed (Google Merchant Center Help)

- `title`: up to 150 characters. `description`: up to 5,000 characters. Both plain text.
- Required for every product: `id`, `title`, `description`, `link`, `image_link`,
  `availability`, `price`. `brand` required for new products in most categories; `gtin`
  strongly recommended when the product has one.
- A feed title can be longer and more literal than the on-page H1. "Stonewashed Linen
  Sheet Set, Queen, 100% European Flax, Natural" is a good feed title and a heavy H1.

## Sources (read 2026-11-26)

- https://developers.google.com/search/docs/appearance/title-link
- https://developers.google.com/search/docs/appearance/snippet
- https://developers.google.com/search/docs/appearance/structured-data/merchant-listing
- https://support.google.com/merchants/answer/7052112
- https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- https://developers.google.com/search/docs/appearance/ai-features
