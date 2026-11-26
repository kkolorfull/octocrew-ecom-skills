---
name: store-audit
description: Finds what stops visitors buying and checks the technical basics of an online store - the phone first screen of home and product pages, the cart, trust, product schema, titles and meta, indexability and AI crawler access, Core Web Vitals and Merchant Center basics. Returns 5-10 ranked fixes in plain words with URL evidence, saves the full findings, and in re-audit mode shows what changed since last time. Use when sales are flat despite traffic, before spending on ads, after a theme or app change, or to check a store is readable by Google and AI assistants.
when_to_use: audit my store, why aren't people buying, conversion audit, my store has traffic but no sales, check my product pages, technical SEO check for my shop, is my store blocking ChatGPT, check my robots.txt, page speed of my store, schema check, re-audit my store, what changed since the last audit
argument-hint: "[store URL or product URLs; 're-audit' to compare with the last run]"
metadata:
  octocrew:
    version: 0.1.0
    stage: store
    reads: [brand, store-facts, catalog, competitors, learnings]
    writes: [assets]
    optional-keys: [PAGESPEED_API_KEY]
---

# Store audit

Most small stores don't lose sales to exotic technical faults. They lose them because the
price, delivery and returns aren't on the first phone screen, because shipping cost shows
up for the first time in the cart, or because a leftover `noindex` hides the best
product from Google. This skill looks where the money leaks, ranks what it finds by how
many buyers it touches, and hands the owner 5-10 fixes in plain words, each with the URL
that proves it. Done means a short ranked list the owner can act on this week, the full
findings saved for whoever does the work, and a snapshot the next audit can compare
against.

The judgment it carries: a finding is worth the owner's time only if it costs sales or
visibility on pages people actually see. Fifty true findings bury the three that matter.

## Context

If `./brand/` or `./brands/` exists, run
`python3 ${CLAUDE_SKILL_DIR}/../start-here/scripts/brand_context.py --for store-audit`
and use what it prints. If the script or python3 isn't available, read the brand folder
directly (`./brands/<name in ./brands/active>/`, else `./brand/`) and the files listed in
`reads:`. If there is no brand folder, work standalone and ask only for what the job
needs. Running `/start-here` first gives better results.

What the brand files give this skill:

- `catalog.md` names the hero products. Audit those pages, not random ones. If it doesn't
  exist, take the first products in the homepage's product block and any "best sellers"
  collection.
- `store-facts.md` is what the store claims (free shipping over $35, 30-day returns).
  The audit checks whether the live pages say the same. When they don't, the live site
  wins and you say which file needs updating.
- `competitors.md`, when present, lets one finding say "two of your three competitors
  show delivery time next to the price". Use it for context, never as the reason for a
  fix on its own.
- `learnings.md` may hold past test results ("sticky add-to-cart lifted mobile
  conversion, n=4 weeks"). Don't re-recommend what was tried and lost.

## Modes

- **Full audit** (default): everything below, homepage plus 3-5 product pages plus one
  collection page plus the cart.
- **Quick check** ("check this product page", one URL): Phase 1 and 2 for that page only,
  three fixes at most.
- **Re-audit** ("re-audit", or a previous `./campaigns/store-audit-*/` exists and the user
  asks what changed): run the same pages again and compare. See Phase 3.
- **Technical only** ("is my robots.txt blocking ChatGPT", "schema check"): Phase 1 and
  the matching section of `references/checks.md`. Skip the first-screen review.

## Phase 1. Collect evidence

Run the page check first; it does the tedious part:

`python3 ${CLAUDE_SKILL_DIR}/scripts/page_check.py <store URL> --products 5 --json ./campaigns/store-audit-<date>/page-check.json`

Add specific product URLs (the hero products) as extra arguments. Add `--pagespeed` to
measure speed; whether that works without `PAGESPEED_API_KEY` depends on Google's shared
quota (see `references/access-and-speed-facts.md`). When the script says "not measured",
use pagespeed.web.dev by hand for the homepage and one product page.

What the script reports per page: title, meta description, H1, canonical, robots meta
and header, JSON-LD types and which Product fields are present or missing, whether the
text mentions price, shipping, returns and reviews (and roughly how far down), word and
image counts. Plus robots.txt: what each search and AI crawler may fetch.

Its blind spot: it reads the HTML the server sends. Review widgets, prices on some
themes and many schema apps load with JavaScript. "Reviews not found" in the script
means "not in the server HTML": check the page in a browser before you call it a fault.
Treat the script as a list of places to look, not a verdict.

Then read by hand, in parallel if you can fan out (one subagent per page type):

1. **Home page on a phone**, about 390px wide. Headline and button text verbatim, what's
   visible before the first scroll.
2. **Two or three hero product pages on a phone.** What's visible before scrolling:
   name, price, delivery line, returns line, review count, the add-to-cart button.
3. **One collection page.** Can a shopper tell products apart from the grid (price,
   rating, a short differentiator), or is it 40 near-identical photos?
4. **The cart.** Add one hero product and open the cart. Shipping cost or threshold
   shown? Express pay buttons? Any surprise fee? Stop at the cart. Never start checkout
   or type personal details.
5. **Policies.** Shipping and refund pages; compare with what product pages promise.

Skip pages behind a login. If the site blocks automated reading, say so and ask for
screenshots of the phone first screen and the cart.

## Phase 2. Judge

Load `references/checks.md` for what good and broken look like in each area, and
`references/access-and-speed-facts.md` and `references/product-data-facts.md` before calling a
robots, speed or schema result a fault. If today is past a facts file's last-verified
date plus its TTL, re-check the lines you need and say so in one line.

The judgment calls that separate a useful audit from a generic one:

- **Absence on the phone screen beats absence in the HTML.** "Delivery time isn't on
  the first screen of your best seller" is a fix. "Delivery text is at 64% of the HTML"
  is a clue.
- **Blocked training crawlers are a choice; blocked search crawlers are a fault.** The
  facts file sorts each bot into one of the two. Read the actual group: a bot named in
  its own group ignores every `*` rule, which is how stores accidentally open or close
  more than they meant.
- **Schema faults matter when they cost a rich result or contradict the page.** Missing
  `gtin` on a handmade product is not a finding. A schema price that differs from the
  page price is.
- **Policy conflicts are trust faults.** "Free returns" on the product page and "buyer
  pays return shipping" in the policy will surface in a review or a chargeback.
- **Speed: name the cause.** "Mobile LCP is slow because the hero image is a 3 MB PNG"
  (illustrative) is actionable. "Performance score 41" is not.
- **Platform defaults are not the owner's fault**, but they are still the owner's
  problem. Say whether the fix is a theme setting, an app setting, a copy change or a
  developer task.

Rank with reach x depth x effort (see the end of `checks.md`). Keep 5-10 fixes. Everything
else goes to the full findings file.

Each fix in the deliverable has four parts, in plain words:

1. What's wrong, in the buyer's terms ("A shopper on a phone sees the price but not when
   the coffee arrives").
2. Evidence: the URL, and the quote or field ("`/products/ethiopia-guji`: first screen
   shows name, price, button; delivery line is below the reviews").
3. Why it costs sales or visibility, in one line.
4. The fix and who does it (theme setting, app setting, copy, developer), with the skill
   that drafts it when there is one.

Example, for the sample store Fernhill Coffee (illustrative):

> **2. Shipping cost first appears in the cart.** Product pages say nothing about
> shipping; the free-over-$35 threshold appears only in the cart drawer
> (`/products/ethiopia-guji`, `/cart`). Shoppers who meet a cost they didn't expect leave
> the cart. Fix: add "Free US shipping over $35 · ships within 48 hours" under the price
> (theme block, 10 minutes), and a "you're $X away" line in the cart drawer (cart app
> setting).

Bad version of the same finding: "Shipping transparency could be improved to optimize
the checkout experience." No URL, no buyer, no fix.

Claim gate: a fix that suggests new copy uses only facts from `store-facts.md` or the
site. If the store doesn't offer free returns, don't write "Add 'Free returns' under the
price". Put it on a **To make this true** list: "Free returns would answer the top
objection; it needs a returns budget and a policy change."

## Phase 3. Re-audit

Find the latest `./campaigns/store-audit-*/page-check.json` and `findings.md`. Run the
script on exactly the same URLs, read from the old JSON, with `--products 0` so the
sitemap doesn't swap in different pages. Then repeat the hand checks for the fixes that
were open.

Report three lists:

- **Fixed** since <date>, with the evidence that it's fixed.
- **Still open**, re-ranked. Say if one got worse.
- **New**: anything that broke since (a theme update reintroduced two H1s; a new app
  added a second Product schema; robots.txt changed).

Compare field by field from the JSON (title, meta, noindex, canonical, schema fields,
crawler verdicts, signals), not from memory. A product that disappeared from the sitemap
is worth a line. Write the result to a new dated folder; don't overwrite the old one.

## Output

Write to `./campaigns/store-audit-<YYYY-MM-DD>/`:

- `audit.md`: the deliverable (below).
- `findings.md`: every finding by area, with evidence, including the small ones.
- `page-check.json`: the script output, kept for the next re-audit.
- `notes.md`: what was checked by hand, what was skipped and why, tools used.

The deliverable:

```
## Store audit: <store>
<date> · what stops visitors buying, and the technical basics

**In one paragraph.** The state of the store and the one thing to do first.

**Fixes, biggest first**
1. <fix title>. <what's wrong> <evidence with URL> <why it costs sales> <fix, who does it>
...

**What's working.** Two to four lines. Owners need to know what not to break.

**To make this true** (only if there are fixes that need a business change)

**Sources and assumptions**
<pages read and when; phone width used; what the script can't see; speed measured or not;
Merchant Center not visible from outside unless shared>

**Files saved:** ...
**What's next:** ...
```

Keep the deliverable to about 800-2,000 words. Add one line to `brand/assets.md`.

## Tools

Free path: the script, a browser at phone width, pagespeed.web.dev, Google's Rich Results
Test for schema the script can't see. With `PAGESPEED_API_KEY` (free, Google Cloud
console), the script measures speed itself. For Merchant Center and Search Console
coverage, ask the owner for the diagnostics export; we use the Search Console API when
it's connected (see TOOLS.md).

## What's next

- `/product-pages`: most first-screen and title fixes are copy; it drafts them with the
  claim gate (~15 min)
- `/ai-shopping-visibility`: once crawlers are allowed, check whether assistants actually
  recommend the store (~15 min)
- `/seo-content`: when the basics are in place and the next gain is search traffic
  (~20 min)
- `/store-audit re-audit` in 2-4 weeks, after the fixes ship, to confirm they stuck
