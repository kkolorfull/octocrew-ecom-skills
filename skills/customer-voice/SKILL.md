---
name: customer-voice
description: Mines what customers actually say, word for word, from the store's reviews, Amazon reviews in the category, Reddit, Trustpilot and YouTube comments, and turns it into segments, use occasions, pains, desired outcomes, objections and purchase triggers, each backed by verbatim quotes with source URLs. Writes brand/customers.md, which product pages, ads and emails quote from. Use before writing copy, when ads or pages feel generic, or to learn why people buy or don't.
when_to_use: what do my customers say, voice of customer, mine my reviews, why do people buy from me, customer research, what are the objections, customer pain points, what words do customers use, analyze reviews, who are my customers
argument-hint: "[store URL or review export CSV; optionally competitor names or 'refresh']"
metadata:
  octocrew:
    version: 0.1.0
    stage: foundation
    reads: [brand, store-facts, catalog, competitors]
    writes: [customers, assets]
    optional-keys: [YOUTUBE_API_KEY]
---

# Customer voice

The best e-commerce copy is mostly the customer's own words, put in the right order.
This skill collects those words where customers talk without being prompted, and sorts
them into what every other skill needs: who buys, for what moment, what hurts, what they
hope for, what stops them, and what tipped them over. Done means `brand/customers.md`
with each finding backed by verbatim quotes and URLs, and a short read of the three
findings that should change the store's copy first. The judgment it carries: a quote
counts when it is specific and repeated, not when it is flattering.

## Context

If `./brand/` or `./brands/` exists, run
`python3 ${CLAUDE_SKILL_DIR}/../start-here/scripts/brand_context.py --for customer-voice`
and use what it prints. If the script or python3 isn't available, read the brand folder
directly (`./brands/<name in ./brands/active>/`, else `./brand/`) and the files listed in
`reads:`. If there is no brand folder, work standalone and ask only for what the job
needs. Running `/start-here` first gives better results.

What each file gives this skill:

- `catalog.md` names the hero products, the ones worth mining first. Reviews of a
  bestseller teach more than reviews spread thin across forty SKUs.
- `competitors.md` names whose reviews to mine. If it's missing, find two or three
  competitors yourself in Phase 1 (whoever customers mention by name, or the top results
  for the hero product's search) and say they were picked for this run only.
- `store-facts.md` lets you mark which objections the store can already answer.

An existing `customers.md` means Refresh mode (below), not a fresh build.

## Phase 1. Map the sources

Default sources, and what each is good for. Pick four or five for the store in front of
you; don't run all of them by habit.

| Source | Best for | Watch out for |
|---|---|---|
| The store's own reviews | Use occasions, the words for the product, what delighted | Skewed positive; review requests go to happy buyers |
| Amazon reviews in the category | Pains and objections at volume; 2-3 star reviews of the category leader | Incentivised and fake reviews; usually pasted by the user (see the facts file) |
| Reddit | Unprompted problems, comparisons, "is X worth it" threads | One loud user can dominate a thread |
| Trustpilot (competitor stores) | Delivery, subscription and service pains; why people leave | Skews to service complaints, rarely about the product itself |
| YouTube comments on reviews and unboxings | First impressions, what surprised people, setup and use | Short, often off-topic; the video's claims colour them |
| Support tickets, post-purchase surveys, return reasons | The pre-purchase questions and the real return causes | Only if the user gives them; never ask for raw customer data with emails |

**Which ones matter more depends on the product.**

- **Consumables and subscriptions** (Fernhill Coffee, sample store): the store's reviews
  and Reddit tell you about taste and routine; Trustpilot tells you about subscription
  friction (skipping, cancelling, late bags), which is often the real objection.
- **Durable goods, higher price** (Loom & Lane, sample store, linen bedding): Amazon 2-3
  star reviews and Reddit comparison threads carry the objections ("pills after a
  month", "shrank", "too rough at first"). YouTube shows what people check on arrival.
- **A store with under about 30 reviews:** its own reviews can't carry the work. Mine the
  category on Amazon and Reddit, and say the findings describe the category's buyers,
  not yet this store's.

**The store's own reviews.** An export is far better than reading pages. Every major
review app exports to CSV (see `references/source-access-facts.md`). With an export, run:

`python3 ${CLAUDE_SKILL_DIR}/scripts/review_sample.py <export.csv> --out <brand dir>/.research/review-sample.md`

It guesses the columns, prints the rating spread, reviews per product, the phrases
customers repeat, and a reading sample: the 1-3 star reviews, the longest 4-5 star ones
and the most recent. Check the "Columns used" line first; if it picked the wrong column,
rerun with `--body`, `--rating`, `--date` or `--product`. Read the sample in full; the
phrase counts point you, they don't replace reading. Without an export, read the review widget on the hero product pages.

**Access limits** change often; `references/source-access-facts.md` records what was
reachable without a login on its verified date. Skip anything behind a login wall
(Instagram, Facebook, TikTok, full Amazon review pages when they redirect to sign-in) and
say so. Never sign in to read reviews.

## Phase 2. Mine in parallel

Run one web search in the main thread first. If it is denied, say so and work from the
review export and whatever the user pastes, instead of fanning out.

Then fan out **one subagent per source**, in parallel. Give each the brief in
`references/evidence-pack.md`: the store, the hero products, the competitors, the
queries to start from, and the evidence-pack format. Budget: about 30 pages and 8
minutes each. A subagent that runs out writes what it has and says so.

Each subagent returns an evidence pack: verbatim quotes with URL, date, star rating if
any, product, and a first tag (pain, outcome, objection, trigger, occasion, words). Not
a summary. The synthesis is yours, because only you see all the sources side by side.

What separates good mining from mediocre (more in `references/mining-judgment.md`, load
it before synthesis):

- **Search where people complain and compare, not where they praise.** On Reddit:
  "<category> worth it", "<competitor> vs", "stopped buying", "switched from". On
  Amazon: the 2-3 star reviews of the category leader, where buyers who wanted to like
  it explain what went wrong.
- **Specific beats emotional.** "Sheets came out of the dryer like cardboard" is worth
  ten "absolutely love them!!". Collect the first kind.
- **The moment before the purchase.** Look for "I finally ordered after...", "ran out
  of...", "we just moved", "bought as a gift for". These are triggers and they write ads.
- **Keep the odd phrasing.** "My 6am lifeline" is copy. "A great morning coffee" is not.
- **Dates matter.** A complaint about a competitor's 2023 subscription terms may no longer
  be true. Keep the date with every quote.

## Phase 3. Synthesise

Load `references/mining-judgment.md` now if you haven't.

Pool the evidence packs. Group quotes into themes. For each theme, count how many
separate people said it (not how many quotes you copied) and across how many sources.
A theme heard from eight people in three sources outranks one heard from twenty people
in one Reddit thread.

Then build the sections of `customers.md`:

1. **Segments.** Two to four, defined by the job and the occasion, not by age or gender.
   "Home brewers upgrading from supermarket beans" and "people buying coffee as a gift"
   behave differently and need different pages. Each segment gets the quote that proves
   it exists and the rough share of reviews it shows up in.
2. **Jobs and use occasions.** When and why the product gets used: "first cup before the
   kids wake up", "guest room for Christmas". These are the scenes for ads and photos.
3. **Pains.** What was wrong before, ranked by how many people said it and how specific
   they were. Mark pains about delivery or service separately: they are fixes for the
   owner, not angles for copy.
4. **Desired outcomes.** What they hoped would change, in their words. Usually the most
   reusable lines for headlines.
5. **Objections.** What stops or nearly stopped them: price, doubt, switching cost,
   subscription fear. For each, mark whether `store-facts.md` already answers it (cite
   the fact) or it goes on a **To make this true** list (what the store would need: a
   guarantee, a sample size, a clearer skip policy).
6. **Purchase triggers.** The events that tipped them: running out, a recommendation, a
   gift date, a bad experience elsewhere. Competitor 1-2 star reviews are the richest
   source of switching triggers.
7. **Words they use.** A short table: their word, the store's current word, where seen,
   how often. "Skip a month" vs "pause plan"; "sheets that get softer" vs "pre-washed".
8. **Sources.** Each source with what was read, how many quotes kept, and the date. What
   was skipped and why.

Every item carries two or three verbatim quotes with URLs. One quote is an anecdote;
put it under "single mentions worth watching" instead of a main section.

**Surprises.** End with the two or three findings that contradict what the store's site
or the owner assumes. These are the most valuable lines in the file, and the easiest to
lose in a long list. Example: Fernhill's homepage leads with origin stories; its reviews
almost never mention origin, but 1 in 4 mention the roast date on the bag.

## Quality check

Before saving, check the file against the anchors in `references/mining-judgment.md`:

- Every quote is verbatim, with a working URL and a date. No paraphrase in quote marks,
  no stitched quotes, typos kept. Quotes from the store's own export have no URL of
  their own: cite the product page URL plus "own review export, <date>".
- Each section's top item is heard from several people across more than one source, or
  it's marked as a single source.
- Segments are defined by job, not demographics.
- Objections are linked to a store fact or the To make this true list.
- No customer names, emails or handles beyond what the public page shows. For the
  store's own export, quote the text and the date only.

Rewrite what fails. At most three rounds. The check stays in working notes.

## Refresh mode

`customers.md` exists and the user says "refresh", or it is over 90 days old. Copy the
old file to `.history/customers.<YYYY-MM-DD>.md`. Re-mine only new material: reviews
since the last date, new threads, the competitors added since. Add new quotes under the
existing themes, add new themes, and move a theme down when it hasn't shown up in the
new material. Never delete old quotes silently; mark a theme "not heard since <date>"
instead. Show a three-line summary of what changed.

## Output

```
## Customer voice: <store>
<date> · what customers say, for copy, ads and product pages

**Three things to act on.**
1. <finding> — "<quote>" (<source>) — <what to change, and which skill>
2. ...
3. ...

**Segments at a glance.** <two to four lines>

**Surprises.** <two or three lines>

**Sources and assumptions**
<sources read, counts, dates; what was skipped (login walls); category vs store data>

**Files saved:**
- ./brand/customers.md (new | updated)
- ./brand/.research/<source>-evidence.md (one per source)

**What's next:** ...
```

The full sections live in `customers.md`; the chat shows the top of it. See
`references/evidence-pack.md` for the file layout of `customers.md`. Add one line to
`brand/assets.md`.

## What's next

- `/brand-voice`: move the voice toward the words customers actually use (~5 min)
- `/product-pages`: answer the top objections above the fold on the hero products
  (~10 min)
- `/ad-creative`: turn the triggers and outcomes into Meta ad angles (~10 min)
- `/competitor-watch`: if switching triggers point at a competitor, see what they
  charge and promise (~15 min)
