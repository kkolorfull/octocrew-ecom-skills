last-verified: 2026-11-26 · ttl-days: 90 · refresh: open chatgpt.com/merchants and help.openai.com "improving the visibility of your store in ChatGPT shopping"; developers.openai.com/api/docs/bots; developers.google.com/search/docs/appearance/ai-features; search "Universal Commerce Protocol AI Mode checkout merchants"; about.ads.microsoft.com blog "Conversations that Convert: Copilot Checkout and Brand Agents" and search "Copilot Checkout" for later news; docs.perplexity.ai/guides/bots; docs.perplexity.ai/api-reference/agent-post; newsroom.paypal-corp.com "PayPal and Perplexity Launch Instant Buy" and search "Perplexity merchant program shopping"; searchengineland.com "Google opens native AI checkout to eligible Shopify merchants"

# How AI shopping answers work (as of the date above)

Load this before the fix list and before running `scripts/ask_perplexity.py`. Each line
names its source and the date it was read. If a line is past its TTL, re-check it before
you tell a store owner to act on it. These programs change every few months.

## ChatGPT

- Shopping results in ChatGPT are live for US users only; more regions and merchants are
  planned. (chatgpt.com/merchants, read 2026-11-26)
- Shopify and Etsy catalogs are already integrated; no extra setup for those sellers.
  Other merchants apply for direct feed access and go on a waitlist. OpenAI says it is
  building a self-serve merchant platform. (chatgpt.com/merchants, 2026-11-26)
- Feeds give the merchant more control over how products appear than ChatGPT crawling
  the site. Richer feed data (images, pricing, reviews) is encouraged.
  (chatgpt.com/merchants, 2026-11-26)
- OpenAI is "moving away from a standalone Instant Checkout experience"; purchases finish
  on the merchant's own site or app. No fees on purchases that start in ChatGPT.
  (chatgpt.com/merchants, 2026-11-26)
- Product picks weigh price, reviews and fit to the shopper's stated needs. Merchants are
  ranked on availability, price, quality, and whether the merchant is the maker or
  primary seller. ChatGPT reads structured metadata from first- and third-party
  providers. "Product results are not ads"; ads are separate.
  (help.openai.com article 11128490, read 2026-11-26)
- Crawlers (developers.openai.com/api/docs/bots, read 2026-11-26):
  - `OAI-SearchBot` surfaces sites in ChatGPT search. Sites that block it are not shown
    in ChatGPT search answers (they may still appear as navigational links).
  - `GPTBot` crawls for model training. Blocking it does not remove the site from
    ChatGPT search; each setting is independent.
  - `ChatGPT-User` fetches a page when a user asks; robots.txt may not apply; it is not a
    search control.
  - `OAI-AdsBot` checks landing pages submitted as ChatGPT ads.

## Google (AI Overviews, AI Mode, Gemini)

- No extra requirements or special markup to appear in AI Overviews or AI Mode: the page
  must be indexed and eligible for a snippet. Keep structured data consistent with the
  visible text. Keep Merchant Center and Business Profile current. No AI text files or
  special schema are needed. (developers.google.com/search/docs/appearance/ai-features,
  read 2026-11-26)
- Controls: robots.txt rules for `Googlebot` govern Search, including AI features.
  `nosnippet`, `data-nosnippet`, `max-snippet` and `noindex` limit what is shown.
  `Google-Extended` governs use in some other Google AI systems and is separate from
  Search. (same page, 2026-11-26)
- Universal Commerce Protocol (UCP), launched 2026-01-11, powers checkout on eligible
  product listings in AI Mode and the Gemini app for eligible US retailers; the retailer
  stays seller of record. Google announced new Merchant Center attributes for
  conversational shopping (answers to common product questions, compatible accessories,
  substitutes), rolling out to a small group first, and a Direct Offers ads pilot in AI
  Mode. (blog.google, "New tech and tools for retailers to succeed in an agentic
  shopping era", 2026-01-11, read 2026-11-26)
- Eligible Shopify merchants (US-based, selling to US customers, with a valid Merchant
  Center account and eligible products in it) can have products surface for direct
  checkout in AI Mode and Gemini, on by default for matched stores. The opt-out is in
  Shopify under Sales channels > Agentic; products then still appear but shoppers buy on
  the merchant's site. Some checkout features (custom pixels, client-side Google
  Analytics, certain bundles) aren't supported in direct checkout.
  (searchengineland.com, "Google opens native AI checkout to eligible Shopify
  merchants", 2026-09-22, read 2026-11-26)

## Microsoft Copilot

- Copilot Checkout launched 2026-01-08, rolling out in the US on Copilot.com; the
  retailer stays merchant of record. Shopify merchants are enrolled automatically after
  an opt-out window and manage it in Shopify admin; PayPal and Stripe merchants apply.
  Microsoft Merchant Center is not required for checkout, but its product feeds "help
  inform organic Copilot results". (about.ads.microsoft.com blog, "Conversations that
  Convert: Copilot Checkout and Brand Agents", 2026-01-08, read 2026-11-26)

## Perplexity

- Crawlers (docs.perplexity.ai/guides/bots, read 2026-11-26):
  - `PerplexityBot` surfaces and links sites in Perplexity results; not used for
    training; respects robots.txt.
  - `Perplexity-User` fetches a page when a user asks; generally ignores robots.txt.
- Checkout in chat through PayPal ("Instant Buy") launched for US users on 2025-11-25;
  PayPal merchants become discoverable in Perplexity through PayPal's "store sync", and
  the retailer stays merchant of record. (newsroom.paypal-corp.com, "PayPal and
  Perplexity Launch Instant Buy", 2025-11-25, read 2026-11-26)
- A free merchant program for sharing product data was announced at the 2024 shopping
  launch (perplexity.ai/hub/blog/shop-like-a-pro). Its current status was not confirmed
  on 2026-11-26: check before recommending it.

## Perplexity API (for `scripts/ask_perplexity.py`)

- Agent API: `POST https://api.perplexity.ai/v1/agent`, bearer token. Body takes `input`
  plus either `effort` (for example `low`) or `model`; web search is the tool
  `{"type": "web_search"}`. The answer is in `output[]` items of `type: message`
  (`content[].text`, with `url_citation` annotations); sources are in items of
  `type: search_results` (`results[]` with `url`, `title`, `date`). Cost is reported in
  `usage.cost.total_cost` (USD). (docs.perplexity.ai/api-reference/agent-post, read
  2026-11-26)
- The older Sonar chat-completions endpoint is deprecated: its docs say support ended
  2026-09-27. The script parses old saved runs too. (docs.perplexity.ai, read 2026-11-26)
- Price per call is on Perplexity's pricing page; check it before a run. Not recorded
  here.

## What the programs have in common

Every assistant now reads product data from two places: a feed or platform integration
(Merchant Center, Shopify's catalog, merchant programs) and the open web (the store's
pages, plus reviews, forums and articles about it). Checkout inside the assistant is
moving fast and is US-first; discovery is what a small store can act on today.
