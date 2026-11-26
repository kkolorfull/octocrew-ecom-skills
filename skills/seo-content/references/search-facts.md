last-verified: 2026-11-26 · ttl-days: 90 · refresh: read developers.google.com/search/updates (all entries since last-verified), developers.google.com/search/docs/fundamentals/ai-optimization-guide, developers.google.com/search/docs/appearance/ai-features, developers.google.com/search/docs/appearance/structured-data/product, developers.google.com/search/blog/2023/08/howto-faq-changes, developers.openai.com/api/docs/bots, docs.perplexity.ai/docs/resources/perplexity-crawlers; run scripts/suggest.py on one seed to confirm the endpoint still answers

# Search facts for store content

Load before choosing markup for an article, before promising an owner a rich result, or
before saying what AI search wants. Read from the pages listed at the end on 2026-11-26.

## Rich results that no longer exist

- **FAQ rich results are gone.** Google's changelog: deprecation notice added 2026-05-08,
  stating the feature "will no longer appear in Google Search starting May 7, 2026";
  documentation removed 2026-06-15 because the feature "is no longer shown in Google
  Search results". FAQ markup earns no rich result anywhere. A question-and-answer
  section is still worth writing for readers and for assistants that lift passages; the
  markup is optional and should not be sold as a ranking or snippet lever.
- **HowTo rich results are gone.** Limited to desktop in August 2023; the post's update of
  2023-09-14 says "As of September 13, Google Search no longer shows How-to rich results
  on desktop" (Search Central blog, "Changes to HowTo and FAQ rich results"). The same
  post had already limited FAQ results to well-known government and health sites. Don't add HowTo markup expecting a result.

## What still applies to store content

- **Product pages, not articles, carry product rich results.** Google's product markup
  has two kinds: merchant listings (pages where the shopper can buy) and product snippets
  (pages that review or describe without selling). A buying guide that reviews several of
  the store's own products is not the place for product markup; the product pages are.
- **Merchant Center feeds.** Google's generative AI guide (2026-05-15) recommends them so
  products are visible "in both AI responses and other Google Search results".
- **Changelog items worth knowing:** `Product.category` and sale price effective dates
  documented 2026-07-07; merchant shipping policy markup documented 2025-11-12.

## Google's AI features (AI Overviews, AI Mode)

From "AI features and your website" and "Optimizing your website for generative AI
features on Google Search" (published 2026-05-15):

- No special requirements: a page needs to be indexed and eligible to show with a
  snippet. "There's also no special schema.org structured data that you need to add."
- Google lists as unnecessary: llms.txt and other AI-specific files (Google Search
  doesn't use llms.txt; changelog 2026-06-15), chunking content into small pieces, and
  rewriting pages for every query variant. Pages made mainly to manipulate AI answers can
  break spam policies, which apply to generative AI responses (changelog 2026-05-15).
- What it asks for: original, "non-commodity" content from first-hand knowledge; crawlable
  text with clear headings; good technical basics; structured data for rich results where
  it still applies.
- Measurement: the guide points to the generative AI performance report in Search
  Console. AI Mode data has counted toward Search Console performance totals since
  2025-06-16 (changelog).
- Preview controls (`nosnippet`, `data-nosnippet`, `max-snippet`, `noindex`) limit what
  Google shows, in AI features too. A store that sets `nosnippet` on articles hides them
  from AI answers.

## Other assistants

- ChatGPT search surfaces sites through OAI-SearchBot; OpenAI says sites opted out of it
  "will not be shown in ChatGPT search answers". GPTBot is the separate training crawler.
- Perplexity surfaces sites through PerplexityBot and says that bot is not used for
  model training.
- So an article can only be cited if the store's robots.txt lets these search crawlers
  in. `/store-audit` checks it.

## Google autocomplete

- `scripts/suggest.py` uses `suggestqueries.google.com/complete/search`, a public but
  undocumented endpoint. It answered normally on 2026-11-26 (seed "linen sheets for",
  English, US). Google can change or rate-limit it without notice.
- Autocomplete shows phrasings people type. It carries no volume. Search Console impressions
  are the free volume signal for queries the store already appears for.

## Sources (read 2026-11-26)

- https://developers.google.com/search/updates
- https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- https://developers.google.com/search/docs/appearance/ai-features
- https://developers.google.com/search/docs/appearance/structured-data/product
- https://developers.google.com/search/blog/2023/08/howto-faq-changes
- https://developers.openai.com/api/docs/bots
- https://docs.perplexity.ai/docs/resources/perplexity-crawlers
