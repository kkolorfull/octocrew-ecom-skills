---
name: start-here
description: Reads an online store (catalog, prices, policies, reviews and first screen), writes the brand files every other skill uses, names the three things most worth fixing, and says which skill to run next. Use first on any new store, when adding a second store or client, or when you don't know where to start.
when_to_use: where do I start, set up my store, read my store, new store, new client, what should I fix first in my shop, marketing for my ecommerce store, which skill should I use
argument-hint: "[store URL; or 'new store' / 'switch to <name>']"
metadata:
  octocrew:
    version: 0.1.0
    stage: foundation
    reads: [brand, store-facts, catalog, voice, customers, competitors, learnings]
    writes: [brand, store-facts, catalog, assets]
    optional-keys: [SHOPIFY_STORE_DOMAIN, SHOPIFY_ADMIN_TOKEN]
---

# Start here

Every other skill in this pack works better when it knows the store: what it sells, at
what price, on what terms, to whom. This skill reads the store once and writes that down
in `./brand/`, so no later skill has to ask again. Done means `brand.yaml`,
`store-facts.md` and `catalog.md` on disk, a short read of the store with the three
fixes most worth making, and a clear next skill. The first run takes about five minutes.

## Context

If `./brand/` or `./brands/` exists, run
`python3 ${CLAUDE_SKILL_DIR}/scripts/brand_context.py --status` and then
`python3 ${CLAUDE_SKILL_DIR}/scripts/brand_context.py --for start-here`.
If the script or python3 isn't available, read the brand folder directly
(`./brands/<name in ./brands/active>/`, else `./brand/`).

Three situations:

- **No brand folder.** A first run. Ask for the store URL if you don't have it, then go
  to Phase 1.
- **A brand folder exists.** Show what's there and how old each file is. Offer to
  refresh the stale ones (over 90 days) or route straight to the job the user came for.
  Don't re-read the whole store unasked.
- **"New store", "new client" or a second URL.** Move to multi-store layout: create
  `./brands/<slug>/`, move an existing `./brand/` into `./brands/<its slug>/` if there is
  one, and write the active slug to `./brands/active`. "Switch to <name>" only rewrites
  `./brands/active`.

If the user arrives with a specific job ("write emails for my abandoned carts"), don't
make them sit through setup. Do a quick read (Phase 1 only, catalog and policies), write
the three brand files, and hand over to that skill in the same turn.

## Phase 1. Read the store

Run the snapshot script first:

`python3 ${CLAUDE_SKILL_DIR}/scripts/store_snapshot.py <url> --out <brand dir>/.snapshot`

It reads the public catalog JSON that most Shopify stores serve, plus the shipping,
refund and terms pages, one request a second. It writes a summary with product count,
price range, thin descriptions and single-image products. If the store is not on Shopify
or the endpoint is closed, it says so; read the sitemap and five representative product
pages with web fetch instead.

With `SHOPIFY_ADMIN_TOKEN` set, read products, collections and policies through the Admin
API instead (read scopes only). It adds drafts, inventory and exact policy text. For a
first read, the public path is enough.

Then read these by hand, in parallel if you can fan out:

1. **The homepage first screen on a phone** (about 390px wide). What is the promise,
   what is the offer, what proves it, what is the one action? Write the headline and the
   primary button text down verbatim.
2. **The best-selling or hero product page.** Look for a "best sellers" collection, the
   homepage's first product block, or ask. Note price, variants, delivery promise, return
   line, review count and rating, and whether those sit above the fold.
3. **Reviews.** Review count and average from the product page widget, plus 10-20 recent
   reviews if visible. Look at the 1-3 star ones first: they say what to fix. Deep mining
   belongs to `/customer-voice`; here you only want the headline.
4. **The checkout path, as far as the cart.** Free shipping threshold, shipping cost
   shown, express pay buttons, surprises. Stop at the cart. Never enter personal details.

## Phase 2. Write the brand files

Write to the active brand folder. Before overwriting, copy the old file to
`.history/<file>.<date>.md`.

**`brand.yaml`**

```yaml
name: Fernhill Coffee
url: https://fernhill.example
platform: shopify          # shopify | woocommerce | bigcommerce | other | unknown
markets: [US]
currency: USD
category: specialty coffee, subscription
price_band: mid            # budget | mid | premium, against the category
updated:
  store-facts: 2026-11-26
  catalog: 2026-11-26
```

**`store-facts.md`**: the fact sheet the claim gate reads. One fact per line, each with
where it came from and the date. Only what the store states or shows.

```
- Free US shipping over $35 (shipping policy page, 2026-11-26)
- 30-day returns on unopened bags (refund policy, 2026-11-26)
- Roasted to order, ships within 48 hours (product page, Ethiopia Guji, 2026-11-26)
- 4.8 average from 1,240 reviews (Judge.me widget on homepage, 2026-11-26)
```

A claim you couldn't find on the site ("organic", "fair trade", "B Corp") doesn't go in
unless the owner confirms it. If they do, note "confirmed by owner" and the date.

**`catalog.md`**: collections, product count, price range and median, the hero products
(three to five, with price and a one-line why), bestsellers if the owner shares them, and
gaps from the snapshot (thin descriptions, single images, items out of stock).

Leave `voice.md`, `customers.md` and `competitors.md` to their own skills. If the user
already has a brand guide, save it as `voice.md` and say `/brand-voice` can check it.

## Phase 3. The read

The deliverable is short. Three fixes, not thirty.

Pick them by expected money, roughly in this order of where small stores usually leak:

1. **The product page doesn't answer the buying questions above the fold.** Price,
   delivery time, returns and reviews. A buyer who can't see them in one screen goes
   looking, and a share of them never come back.
2. **No abandoned cart or welcome flow,** or one that sends a single email. Check the
   footer signup and test it if the user allows. Usually the cheapest money in the
   store.
3. **The homepage says what the store is, not why to buy here.** "Specialty coffee
   roasters" versus "Roasted the day it ships. At your door in three days."
4. **Thin or copied product descriptions** across most of the catalog (the snapshot
   counts them). This hurts search and AI shopping answers alike.
5. **Shipping cost appears for the first time at checkout.**
6. **Reviews exist but are buried,** or the review count is low against the order volume.

The order is a default. When the store in front of you has a bigger leak, lead with it.

For each fix: what you saw (with the URL), why it costs sales, the skill that fixes it.

## Output

```
## Store read: <name>
<date> · first read, for planning the next steps

**The store in one paragraph.** What it sells, to whom, at what price, on what terms.

**Three fixes, biggest first**
1. <fix> — <what you saw, with URL> — <why it costs sales> — run /<skill>
2. ...
3. ...

**What's working.** Two or three lines. Owners need to know what not to break.

**Sources and assumptions**
...

**Files saved:** ...
**What's next:** ...
```

Add one line to `assets.md`.

## Which skill does what

Use this to route, here and whenever the user asks "which skill":

| The user wants | Skill |
|---|---|
| Sound like the brand everywhere | `/brand-voice` |
| Know what customers actually say: pains, objections, words | `/customer-voice` |
| Know what competitors charge, offer and advertise | `/competitor-watch` |
| Better product titles, descriptions and collection pages | `/product-pages` |
| Find what stops visitors from buying, and the technical basics | `/store-audit` |
| Blog posts and buying guides that bring search traffic | `/seo-content` |
| Get recommended by ChatGPT, Perplexity and Google's AI answers | `/ai-shopping-visibility` |
| Meta ads: angles, copy, creative briefs | `/ad-creative` |
| Klaviyo flows: welcome, cart, post-purchase, win-back | `/email-flows` |
| Social posts from products and content | `/social-posts` |
| What the numbers say this week, and what to do | `/weekly-store-report` |

Default order for a new store: `/customer-voice` and `/brand-voice` first (everything
else quotes them), then the fix the read ranked first.

## What's next

- `/customer-voice`: every page, email and ad after this quotes it (~10 min)
- `/brand-voice`: so the copy sounds like the store, not like a template (~5 min)
- The skill behind fix #1 from the read
