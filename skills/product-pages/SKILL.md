---
name: product-pages
description: Writes product titles, descriptions, SEO titles, meta descriptions and collection page intros that answer what a buyer asks before paying - what it is, who it's for, what makes it different, materials and specs, delivery and returns, care. Every claim is checked against the store's facts. Works on one product or a batch from the catalog, starting with hero products that have thin copy. Use when product pages are thin, copied from the supplier, inconsistent, or not converting, before a launch, or when an audit flags product copy.
when_to_use: write a product description, rewrite my product pages, product copy, my descriptions are too short, supplier descriptions, collection page text, SEO title and meta for products, product titles, improve my product page, describe this product, bulk product descriptions, category page intro
argument-hint: "[product URL, product name, or 'batch' for the catalog]"
metadata:
  octocrew:
    version: 0.1.0
    stage: store
    reads: [brand, store-facts, catalog, voice, customers, learnings]
    writes: [catalog, assets]
---

# Product pages

A product page has one job: let the right buyer decide yes without leaving the page to
look for answers. Most small-store pages fail it in a predictable way: a mood line, a
supplier paragraph, no size, no delivery time, no word on returns. This skill writes
product titles, descriptions, SEO titles, meta descriptions and collection intros that
answer the buying questions with the store's own facts, in the store's voice, using the
customers' words. Done means paste-ready copy for each page, a short list of facts the
owner needs to supply or make true, and the catalog file updated with what was done.

The judgment it carries: specific beats beautiful. A plain line with a fact ("fits
mattresses up to 40 cm deep") sells more than a polished line without one, and a claim
the store can't back is a liability, not copy.

## Context

If `./brand/` or `./brands/` exists, run
`python3 ${CLAUDE_SKILL_DIR}/../start-here/scripts/brand_context.py --for product-pages`
and use what it prints. If the script or python3 isn't available, read the brand folder
directly (`./brands/<name in ./brands/active>/`, else `./brand/`) and the files listed in
`reads:`. If there is no brand folder, work standalone and ask only for what the job
needs. Running `/start-here` first gives better results.

What each brand file does here:

- `store-facts.md` is the claim gate's source. Shipping, returns, guarantees,
  certifications, origin, review counts.
- `customers.md` supplies the objections to answer and the words to answer them in. If
  it's missing, read the product's 1-3 star reviews and the store's FAQ, and say in one
  line that `/customer-voice` would sharpen the copy.
- `voice.md` sets tone and the do/don't words. If missing: plain, specific, friendly, no
  exclamation marks.
- `catalog.md` names hero products and gaps. `learnings.md` may say what worked before
  ("bulleted specs above the story lifted add-to-cart, n=6 weeks"); follow it and say so.

## Modes

- **One product** (a URL or a name): read the page, write the full set.
- **Batch** ("rewrite my product pages", "all descriptions"): plan first (Phase 1), then
  write in groups of five, showing the first group before doing the rest.
- **Collection intros**: one per collection, usually alongside a batch.
- **Quick** ("rewrite this title", "a meta description for X"): skip research, deliver
  the line, one line of what's next.

## Phase 1. Pick and gather

**For a batch, prioritize.** Read `<brand dir>/.snapshot/products.json` if `/start-here`
wrote it (it holds `description_words`, `images`, price and availability per product),
plus `catalog.md`. Order:

1. Hero or best-selling products with descriptions under about 50 words.
2. Products the owner says sell or that get ad traffic, with thin copy.
3. Products with supplier copy (the same text appears on other sites: search a distinctive
   sentence in quotes).
4. Everything else, collection by collection.

Skip gift cards, samples and bundles that only need one line. Show the plan as a short
table and ask before writing more than ten pages.

**For each product, gather facts** from: the product page (variants, sizes, price,
materials, care, the photos: labels and packaging often hold facts the copy doesn't),
`store-facts.md`, the product's reviews (1-3 stars first: they're the objections), and
anything the owner supplied. Write each fact down with its source in `notes.md`.

**Find the product's buying questions.** Every category has its own. Default set, then
adjust (examples from the sample stores Fernhill Coffee and Loom & Lane, both fictional):

| Question | Coffee (Fernhill) | Bedding (Loom & Lane) |
|---|---|---|
| What is it, exactly? | Whole bean or ground, size, roast | Set contents, size, fabric |
| Is it for me? | Taste profile, brew method | Sleeps hot, deep mattress |
| Why this one? | Process, origin, freshness | Stonewashed, certified, trial |
| Specs | Weight, origin, process, roast date | Dimensions, pocket depth, weight |
| Delivery and returns | Roast-to-ship time, threshold | Trial terms, threshold |
| Care or use | Grind, brew ratio, storage | Wash, dry, ironing |

The objection that stops most buyers goes highest. For linen it's "scratchy"; for a
light roast it's "will it taste sour"; for a $240 set it's "what if I don't like it".

## Phase 2. Write

**Product title (H1).** The name a shopper would say, plus the qualifier that separates
it from its siblings. "Stonewashed Linen Sheet Set", not "The Sleep Set". Keep it the same
everywhere (H1, cart, emails); creativity goes in the description.

**Description, default shape:**

1. **Opener, one or two sentences.** What it is and who it's for, with the main
   difference. No warm-up.
2. **Labeled lines or bullets for the buying questions**, in the order buyers ask them.
   Bold labels let a phone skimmer jump. Each line holds a fact.
3. **Detail below**: the story, the origin, the long care notes, the size chart. Readers
   who want it scroll; the rest have already decided.

Length follows the price and the doubt, not a word count. A $19 bag of coffee a
subscriber reorders needs 80-150 words; a $240 sheet set a first-time buyer is nervous
about can carry 250-400. Short pages that answer everything beat long ones that don't.

**What separates good from mediocre:**

- **Benefits carried by facts.** "Ships within 48 hours of roasting, so it's fresh when it
  arrives" — the fact first, the benefit as its consequence. A benefit with no fact behind
  it ("unbeatable freshness") is filler.
- **Customer words, quoted from `customers.md`.** If buyers say "I sleep so hot", write
  "if you sleep hot", not "for thermoregulation". Never invent a customer phrase.
- **Steer the wrong buyer away.** "If you like dark, chocolatey coffee, start with the
  Brazil instead." It costs one sale and saves a return and a 2-star review.
- **Answer the review complaints.** A recurring 3-star complaint gets a plain line in the
  copy (fit, size, taste). If the complaint is fair and nothing answers it, it goes on
  **To make this true**.
- **No category boilerplate.** "Premium quality", "perfect for any occasion", "crafted
  with care" fit every product, so they sell none. Cut them.

**SEO title and meta description.** Load `references/listing-facts.md` first; it holds
what Google says about length, truncation and where snippets come from. The judgment:
the product and its main qualifier lead, the store name goes last, and no two pages
share a title. The meta description is a reason to click, built from two or three facts,
unique to the page. Write the opener as if it will be the snippet, because it often is.

**Collection intro.** Two to four sentences above or below the grid: what's here, how to
choose, where to start. It helps shoppers and gives search engines and AI assistants
text to read on a page that is otherwise just a grid. See the anchors file for a good
and a bad one.

**Feed titles,** if the owner runs Shopping ads or free listings: a longer, literal
variant (product, size, material, colour) within the feed limit in the facts file.
Separate from the H1.

## Phase 3. The claim gate

Every line that states a fact about the product, the store or its customers must trace
to: the product page, `store-facts.md`, a review (quoted, attributable), the owner's
brief, or research with a source. Before handing over, go line by line:

- **Backed:** keep.
- **General knowledge about the material or category** ("linen lets air through",
  "whole beans stay fresh longer than ground"): keep, phrased generally, never as a test
  result for this product.
- **Not backed:** cut it, or move it to **To make this true** with what it would take
  ("'Ethically sourced' needs the importer's name and what was paid; the owner has it?").

Watch the usual traps on store pages: "organic", "sustainable", "eco-friendly",
"handmade", "hypoallergenic", "best-selling", "award-winning", "thousands of happy
customers", made-up dimensions or weights, a delivery promise stronger than the
shipping policy, and health claims of any kind. Numbers in your draft come from the page
or the fact sheet; when you need an example number in notes, mark it illustrative.

## Phase 4. Quality check

Load `references/copy-anchors.md`. Score each draft 1-10 on clarity, buying questions,
specificity and proof, customer words, scannability, difference, voice fit, and the SEO
title and meta. Rewrite anything under 7, at most three rounds. A line that fails the
claim gate caps "specificity and proof" at 3 until it's fixed.

When a page can't reach 7 because facts are missing (no size, no materials, no care
info), stop polishing. Ask the owner the two or three questions that would unlock it.

For a worked example of the whole output, see `references/worked-example.md`.

## Output

Write files first, then summarize in chat.

- `./campaigns/product-pages-<YYYY-MM-DD>/<product-handle>.md`: one file per product
  with H1, description (as it would appear), SEO title, meta description, feed title if
  asked, and **To make this true**.
- `./campaigns/product-pages-<YYYY-MM-DD>/collections.md`: collection intros, if any.
- `./campaigns/product-pages-<YYYY-MM-DD>/notes.md`: facts with sources, scores, open
  questions for the owner.
- `catalog.md`: under a "Copy status" heading, one line per product written (date,
  file). Copy the old file to `.history/` first.
- One line per product (or one per batch) in `assets.md`.

In chat:

```
## Product copy: <product or batch>
<date> · paste-ready copy for <n> product pages

<For one product: the full copy. For a batch: the first product in full, then a table of
the rest: product, words before/after, the main objection answered, open questions.>

**To make this true**
- <claim the owner wants, and what it would take>

**Sources and assumptions**
<what was read, what came from the owner, what was general knowledge>

**Files saved:** ...
**What's next:** ...
```

Pasting the copy into the store is the owner's step. This skill never edits the live
store; with Admin API access it reads products only.

## What's next

- `/store-audit`: check the first phone screen now shows price, delivery, returns and
  reviews with the new copy (~10 min)
- `/customer-voice`: if `customers.md` was missing, the next round of copy gets much
  sharper with real objections (~10 min)
- `/seo-content`: buying guides that link to these pages bring searchers who aren't ready
  to buy yet (~20 min)
- `/ad-creative`: the facts and objections gathered here are the raw material for ads
  (~15 min)
