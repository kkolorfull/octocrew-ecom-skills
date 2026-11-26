# Fix playbook

Load this when writing the fix list. Each fix is tied to a pattern you saw in the
answers. Never hand over the whole playbook: pick the 3-6 fixes the evidence points to.
Program details and crawler names live in `ai-shopping-facts.md`.

## 1. Product data the assistants can read

**What you see in answers:** the assistant names the store but gets the price, sizes or
stock wrong; it recommends a competitor's product that is no better on paper; it never
shows the store's products in shopping cards, only in text.

**Checks, cheapest first:**

- **Prices and key specs in the page text,** not only in images, tabs that load on
  click, or a variant picker. Fetch the product page as plain text: if the price, size,
  weight, materials or roast date aren't in that text, an assistant reading it won't see
  them either.
- **Product structured data** (schema.org `Product` with `Offer`: name, image, price,
  currency, availability, brand; `AggregateRating` only if reviews are on the page).
  Most Shopify themes output it; check that it matches the visible price and the
  selected variant, because a mismatch costs trust with both Google and the shopper.
  Test with Google's Rich Results Test.
- **robots.txt and the CDN/bot settings** don't block the search crawlers listed in the
  facts file. Blocking training crawlers is a separate choice and doesn't remove the
  store from AI search; say so when an owner wants to "block AI".
- **Google Merchant Center feed** live and free of disapprovals, with GTIN where the
  product has one, a specific product type, and the attributes buyers filter on (size,
  material, colour, pack size). This feeds Google's shopping surfaces, AI Mode included.
- **Microsoft Merchant Center feed** for Copilot; Microsoft says its feeds inform organic
  Copilot results (facts file).
- **Assistant merchant programs.** Shopify stores are already integrated with ChatGPT
  shopping and enrolled in Copilot Checkout and Google's direct checkout when eligible
  (facts file). Check Shopify's Sales channels > Agentic settings rather than applying
  twice. Non-Shopify stores: note the application path from
  the facts file and the waitlist.

**Good vs mediocre:** a mediocre fix says "add schema". A good fix names the page, the
missing field, and what the assistant got wrong because of it: "The 12 oz Ethiopia Guji
page shows the price only inside the variant picker; Gemini quoted the old $18 price.
Put the current price in the page text and in the `Offer`."

## 2. Third-party sources the assistants cite

**What you see:** the same 4-8 domains appear across citations: roundup articles ("best
coffee subscriptions 2026"), Reddit threads, review sites, YouTube reviews, sometimes
marketplaces. Competitors named in the answers are the ones those pages name.

**What to do, in order of payoff for a small store:**

1. **List the cited pages that name competitors but not the store.** For each: who wrote
   it, when it was last updated, whether it takes submissions or updates. Roundups are
   refreshed; editors want a product sample, a clear point of difference and a fact sheet.
   A draft pitch is fine; sending it is the owner's job.
2. **Reddit and forums.** Find the threads assistants cite. The store doesn't post ads
   there. If the founder takes part, it is as a named person answering the actual
   question, and the subreddit's rules come first. Mostly, this tells you what buyers
   believe about the category.
3. **Review platforms the assistants cite** (Trustpilot, category-specific sites). A
   store with reviews only in its own widget is invisible to an assistant that looks
   for outside proof. Ask recent buyers to review there, never with a reward for a good
   review.
4. **YouTube.** If the logs show review videos among the cited sources, seeding product
   to two or three small reviewers in the niche is the basic version.

**Trade-off:** third-party work is slow (weeks to months), on-site fixes are fast. Let
the run log decide which matters more for this store: if most citations on `best-for`
and `is-good` answers are outside pages, outside work moves more answers; if the
store's own pages are cited but misread, fix the pages first.

## 3. Consistent facts across the web

**What you see:** the assistant states something false: an old price, a discontinued
product, free shipping that ended, a wrong origin, "no subscription option".

**What to do:**

- Trace each wrong fact to a source: often an old roundup, a stale marketplace listing,
  the store's own outdated FAQ or a cached about page.
- Fix the store's own pages first (same day). Then ask the third-party owner for an
  update, with the correct fact and its proof.
- Make the canonical facts easy to find in one place on the site: shipping, returns,
  origin, certifications, what the subscription includes. Plain text, one fact per line.
  `store-facts.md` is the source.

Wrong facts rank above visibility gaps in the fix list. A shopper who reads a wrong
shipping price from an assistant leaves at the cart, and you never learn why.

## 4. Content that answers comparison questions

**What you see:** for `vs`, `best-for` and `problem` queries, the cited pages are
comparison guides and how-to articles, and none are the store's.

**What to do:**

- One page per real comparison buyers make: "French press vs pour-over: which beans to
  buy", "Linen vs percale for hot sleepers". Answer in the first two sentences, then
  the detail. Be fair to the option the store doesn't sell, or the page won't be cited.
- A "how we compare" page that states the facts (price per cup, roast-to-ship time,
  pause and skip terms) against the category, without naming and attacking competitors.
- Buying guides for the `best-for` constraints that show up in `customers.md`.
- Hand the briefs to `/seo-content`. This skill picks the topics; that one writes them.

**Good vs mediocre:** mediocre is "write more blog posts". Good is "Perplexity cited
three comparison guides for q02 (French press, not bitter); none mentions roast level.
Write 'Best roast for a French press if you hate bitterness', answer first, with the two
Fernhill coffees that fit and one grocery option, to be fair."

## What not to recommend

- An `llms.txt` file or AI-only markup as a main fix. Google says no special files or
  markup are needed for its AI features (see the facts file). Fine as a low-priority
  extra; never a headline fix.
- Writing pages "for AI" that a person wouldn't read. Assistants cite pages people link
  to and trust.
- Fake reviews, paid placements dressed up as editorial, or posting from fake Reddit
  accounts. Besides being wrong, they get found and the store's name gets attached to
  the finding.
- Anything that promises a ranking. Nobody controls these answers. Say what moves the
  odds.
