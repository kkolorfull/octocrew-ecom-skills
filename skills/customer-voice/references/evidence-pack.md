# Evidence packs and the customers.md layout

Part 1 is the brief each mining subagent gets. Part 2 is the format it returns. Part 3
is the layout of `brand/customers.md`, with an excerpt for the sample store Fernhill
Coffee (fictional; all quotes and URLs below are illustrative).

## Part 1. Subagent brief

Fill the angle brackets and send one brief per source.

```
You are mining verbatim customer language from <source> for <store> (<one line on
what it sells and at what price>). Hero products: <list>. Competitors: <list>.

Start from these searches or pages: <3-6 queries or URLs>.
Read the threads, reviews or comments themselves, not search snippets.
Skip anything behind a login and note it. Never sign in.

Collect quotes that are specific: a moment, a problem, a comparison, a number, an
odd phrase. Skip generic praise ("love it", "great product") unless it names why.
Prefer 2-3 star reviews and comparison threads. Copy quotes exactly, typos included;
mark cuts with "...". One quote per row.

Budget: about 30 pages and 8 minutes. When it runs out, return what you have and say
what you didn't reach.

Return the evidence pack in the format below, nothing else.
```

Default searches per source, to adapt:

- **Reddit:** "site:reddit.com <category> worth it", "<competitor> vs", "<category>
  subscription cancel", "best <product> for <occasion>", "<product> after a month".
- **Amazon:** the category's top three products for the hero product's search; 2-3 star
  reviews first, then 4-star. Usually these come pasted by the user (full review pages
  need a sign-in); mark them "pasted by user" with the product URL.
- **Trustpilot:** each competitor's review page, sorted by most recent; read 1-2 star
  first.
- **YouTube:** "<product type> review", "<competitor> unboxing", "<product> after 6
  months"; comments on the top three videos.

## Part 2. Evidence pack format

```
## Evidence pack: <source> · <date> · <n> quotes kept · <pages read>

| # | Quote (verbatim) | URL | Date | Stars | Product / brand | Tag | Who (as stated) |
|---|---|---|---|---|---|---|---|
| 1 | "..." | https://... | 2026-10-14 | 2 | <competitor> linen sheets | objection | "side sleeper, hot at night" |

Tags: pain, outcome, objection, trigger, occasion, words, service (delivery, refunds,
subscription admin), other.

**Not reached:** <pages or searches skipped, and why>
**Notes:** <at most 3 lines: patterns noticed, anything that looked fake or incentivised>
```

"Who (as stated)" holds only what the person said about themselves in the post ("new
parent", "been drinking specialty for years"). Never a username or a guess.

## Part 3. customers.md layout

Downstream skills read these headings. Keep them.

```markdown
# Customers: Fernhill Coffee
Updated 2026-11-26 · sources: 412 own reviews (Judge.me export), Amazon (3 products),
Reddit (14 threads), Trustpilot (2 competitors) · 96 quotes kept

## Segments
### Upgraders from supermarket beans (~45% of own reviews)
Job: better coffee at home without learning a hobby.
- "I just wanted coffee that doesn't taste burnt. This is it." (own review, 5★, 2026-09-03)
- "Not a coffee snob, just tired of the bitter stuff" (reddit.com/r/Coffee/..., 2026-08)

### Gift buyers (~15%)
...

## Jobs and use occasions
- First cup before the house wakes up: "my 6am lifeline" (own, 5★, 2026-10-02); ...

## Pains
1. Stale beans from supermarkets (heard from 31 people, 3 sources)
   - "No roast date on the bag, just a best-before two years out" (reddit..., 2026-07)
   - ...
### Service pains (for the owner, not for copy)
- Late subscription bags (9 people, own reviews + Trustpilot on competitors)

## Desired outcomes
- "Coffee that tastes like the café one" (12 people) ...

## Objections
| Objection | Heard from | Answered by | Status |
|---|---|---|---|
| "Subscriptions are a pain to cancel" | 14, 3 sources | "Skip or cancel any time from your account" (store-facts, FAQ) | Answered; not shown on product page |
| "What if I don't like the roast?" | 7, 2 sources | none | To make this true: a first-bag swap policy |

## Purchase triggers
- Ran out of the last bag from a competitor that arrived late: "Third late box from
  <competitor>. Trying these." (Trustpilot, 2026-10-11)

## Words they use
| Their words | Our words | Where | How often |
|---|---|---|---|
| tastes like | tasting notes | own reviews | 41 |
| skip a month | pause your plan | own, Reddit | 12 |

## Single mentions worth watching
- ...

## Surprises
- Origin is our homepage lead; 6 of 412 reviews mention it. Roast date: 97.

## Sources
| Source | What was read | Quotes kept | Date | Skipped |
|---|---|---|---|---|
| Judge.me export | 412 reviews, sample of 75 read in full | 38 | 2026-11-26 | |
| Amazon | visible reviews on 3 product pages | 14 | 2026-11-26 | full review pages (sign-in) |
```
