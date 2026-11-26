---
name: brand-voice
description: Reads how a store already talks (site, product copy, emails, public social) and how its customers talk in reviews, then writes brand/voice.md, a voice summary, words to use and avoid, sample lines and a per-channel table for product pages, email, Meta ads, Instagram, TikTok and customer service. Check mode scores existing copy against the voice and flags AI-sounding lines. Use before writing any copy, when copy sounds generic, or to check a draft is on brand.
when_to_use: brand voice, tone of voice, how should my brand sound, make this sound like us, this copy sounds generic, this sounds like AI, is this on brand, check my copy, voice guide, write a style guide for my store
argument-hint: "[store URL; or 'check' plus the copy to check]"
metadata:
  octocrew:
    version: 0.1.0
    stage: foundation
    reads: [brand, store-facts, catalog, customers]
    writes: [voice, assets]
    optional-keys: []
---

# Brand voice

Every skill that writes copy reads `brand/voice.md`. This skill writes it from evidence:
the words the store already uses where it sounds most like itself, and the words its
customers use about it. Done means a voice file specific enough that a freelancer who
has never seen the store could write a product description the owner would sign off,
and a check mode that tells a draft where it drifts. The judgment it carries: a voice is
a set of choices that rule things out, not a list of nice adjectives.

## Context

If `./brand/` or `./brands/` exists, run
`python3 ${CLAUDE_SKILL_DIR}/../start-here/scripts/brand_context.py --for brand-voice`
and use what it prints. If the script or python3 isn't available, read the brand folder
directly (`./brands/<name in ./brands/active>/`, else `./brand/`) and the files listed in
`reads:`. If there is no brand folder, work standalone and ask only for what the job
needs. Running `/start-here` first gives better results.

What each file gives this skill:

- `customers.md` sets the register ceiling. If customers write "this coffee slaps" and
  "my 6am lifeline", a voice built on "expertly curated single-origin offerings" is
  talking past them. If the file is missing, read 15-20 reviews yourself (Phase 1) and
  say the voice was built without a full customer read.
- `store-facts.md` and `catalog.md` keep sample lines honest. Every sample line in
  `voice.md` uses a real product and a real fact, so later skills copy a true pattern.
- An existing `voice.md` means this is an update or a check, not a fresh build.

## Modes

| Mode | When | What happens |
|---|---|---|
| **From the site** (default) | A live store with some copy the owner wrote | Read the corpus, write `voice.md` |
| **From scratch** | New store, or every page is supplier or theme copy | Three questions, customer words, then `voice.md` |
| **Check** | "Is this on brand", "check this email", a draft pasted in | Score the copy against `voice.md`, mark the lines to change |
| **Update** | `voice.md` exists and the user wants a change | Change what was asked, keep the rest, show what moved |

If a URL is available (message, `brand.yaml`), start from the site. Don't interview a
store owner whose site already answers the questions. If the user hands you a brand
guide, save it as the starting `voice.md`, then run Check on the live site against it:
guides often describe the voice the owner wants, while the site shows the one they have.
Say which one the file now follows.

## Phase 1. Gather the corpus

Voice lives in the copy the owner wrote with care. Most of a store's text is not that.

**Read these, in this order of weight:**

1. **About or "our story" page.** The owner's own words, usually the closest to how they
   talk.
2. **Three to five product descriptions the owner clearly wrote:** the hero products,
   anything with a story or a strong opinion. Fernhill Coffee (sample store) writes its
   own tasting notes; those carry the voice. Its grinder and filter listings are
   supplier text and carry none.
3. **Homepage first screen and collection intros.** Short, high-stakes lines; they show
   what the brand chooses to lead with.
4. **Microcopy:** cart notes, shipping page, FAQ answers, the out-of-stock line, the
   newsletter signup. Small brands often sound most like themselves here, because nobody
   polished it.
5. **Emails and social the user gives you,** or public pages you can read without a
   login. Skip Instagram, Facebook and TikTok pages; they sit behind a login wall. Ask
   for three recent captions pasted in if social matters for this store.
6. **Reviews: 15-20 of them,** mixed ratings. Not to copy the store's voice from, but to
   hear the customer's: the words they use for the product, the problem and the moment
   they use it.

**Skip:** theme default text ("Shop now", "Subscribe to our newsletter"), review-app
widgets, legal pages, supplier descriptions (they often appear word for word on other
stores; search one sentence in quotes to check), and anything an app injected.

Run one web search in the main thread first. If the store has a lot of surface (blog,
email archive, two markets), fan out one subagent per source type, about 30 pages and
8 minutes each, returning verbatim excerpts with URLs. A small store's corpus fits in
the main thread.

**Too thin to read a voice from** (under about 800 words of owner-written copy): say so,
use what there is as evidence, and add the three from-scratch questions below.

## Phase 2. Read it like an operator

A weak read lists topics and adjectives: "talks about quality, warm tone". A useful
read records habits you could hold a new draft against: where the price shows up,
whether sentences start with the product or the buyer, which words never appear. For
each item below, write the finding and pin it to a quote from the corpus.

- **What the brand leads with.** Sensory detail, origin story, price, convenience,
  founder, a stance against the category? Fernhill leads with roast date and taste;
  Loom & Lane (sample store, linen bedding) leads with how the sheets feel after ten
  washes. The lead is the voice's spine; channels change everything else first.
- **Who is talking and to whom.** "We" (a team), "I" (a founder), or the product as
  subject. "You" addressed as an expert, a friend, a busy parent?
- **Sentence habits.** Short and declarative, long and descriptive, fragments? Where do
  they use a question? Count, don't guess: take ten sentences and look at the spread.
- **Repeated words and coinages.** The two or three words the brand uses that its
  competitors don't. These go straight to the "use" list.
- **What it never does.** No discount talk, no emoji, no superlatives, no jargon? The
  absences are the most useful rules, because they are what a model adds by default.
- **How it handles the hard moments.** A delay, an out-of-stock, a price rise. Read the
  shipping page and FAQ for this. Customer service voice comes from here.
- **Humour.** None, dry, playful, self-aware? Where it shows up and where it stops.

Then three tests before you write anything down:

1. **The swap test.** Put each trait you found next to a competitor's homepage. If the
   trait also describes them ("friendly, passionate, quality-focused"), it isn't a trait.
   Rewrite it until it would fail on the competitor.
2. **The customer gap.** Lay the store's words next to the customers' words. Fernhill
   says "naturally processed Ethiopian heirloom"; customers say "tastes like
   blueberries". When the gap is wide, the voice should move toward the customers on
   product pages and ads, and can stay more expert in long-form. Say which way you moved
   it and why.
3. **Mixed voice.** Most stores have two or three voices: the founder's early pages, an
   agency's homepage, a freelancer's blog. Pick one as the base: the one on the pages
   that sell best (ask, or use the hero products), not the one that reads best to you.
   Name the others as "don't copy" with an example.

**From scratch.** No usable corpus. Ask three questions, no more:

1. "What would you say to a friend who asked why they should buy from you and not
   <the obvious alternative>?" (Answer typed, in their words. It becomes the spine.)
2. "Which store in your category would you hate to be mistaken for, and why?"
3. "Is there a line on your site, in an email or a post you're proud of?"

Combine the answers with the customer words and write the file. Say at the top that
it rests on the owner's answers and reviews, and should be re-read once the store has
published its own copy. Put more weight on the sample lines than usual: an owner who
marks each of five lines "yes" or "not us" settles more than a long questionnaire.

## Phase 3. Write voice.md

Load `references/voice-anchors.md` before writing. It has a full example file for
Fernhill Coffee and the 3/10 vs 8/10 anchors used in the quality check.

The file has these sections, in this order. Downstream skills read them by heading.

**Summary.** Three to five sentences anyone can apply: who is talking, to whom, what
the copy leads with, the one thing it never does. No adjectives without a behaviour
attached.

**Traits.** Three or four, each as "X, not Y", with the rule it implies and one line from
the corpus that shows it. "Specific, not poetic: name the roast date, the origin and the
taste; skip metaphors about mornings" beats "authentic and warm".

**Words we use / words we don't.** Two short lists. The "use" list holds the brand's own
words plus the customer words worth adopting, each with where it came from. The "don't"
list holds the category clichés and the words the store has outgrown, each with what to
say instead. Add the AI tells that matter most for this store from
`references/ai-tells.md` (five to eight, not the whole list).

**Sample lines.** Five to ten, each tagged with its channel, each using a real product
and a fact from `store-facts.md`. Mix them: a product page opener, an email subject, a
Meta ad first line, a caption, a customer service reply to a late order. These are the
pattern later skills imitate, so every one must pass the claim gate.

**By channel.** A table with one row each for product pages, email, Meta ads,
Instagram, TikTok and customer service. Columns: what changes (length, formality, how
fast the point arrives), what stays, one example line. Platform length rules belong in
`references/channel-facts.md`; read it when you fill the table and cite the limit
rather than restating it. Judgment that holds across stores:

- **Product pages** carry the most information and the least personality per line. The
  voice shows in word choice and order, not in jokes. The buying facts come first.
- **Email** is the closest to the founder talking. First person often works even when
  the site says "we".
- **Meta ads** borrow the customer's words more than any other channel. The first line
  does the work; it should sound like a review, a fact, or a problem the buyer has, not
  a tagline.
- **Instagram** sits between email and ads: the caption's first line is a hook, the rest
  can be the brand at its most relaxed.
- **TikTok** is spoken, not written. Write it the way the owner would say it on camera,
  then cut a third.
- **Customer service** is the voice under stress: plain, warm, fast to the fix, no
  brand flourishes when someone's order is late.

**Evidence.** The quotes behind each trait, with URLs, and the date read. Short. This is
what lets the next person check or update the file without re-reading the site.

## Quality check

Before saving, score the draft file against the anchors in
`references/voice-anchors.md` on four dimensions: specificity (would the swap test pass),
evidence (is each trait pinned to a quote), usability (could a stranger write a product
description from it), and honesty (do the sample lines pass the claim gate). Rewrite
anything under 7. At most three rounds. The scores stay in working notes.

Then a blind test, when you can: put three of your sample lines next to three lines from
a close competitor's site, unlabeled, and ask whether the difference is obvious. If it
isn't, the traits are still too general.

Show the user the Summary, the traits and the sample lines, and ask them to mark any
line that "isn't us". One round of their edits usually beats three rounds of yours.
Update the file with what they change, and treat their rewrites as the strongest
evidence in it.

## Check mode

Input: copy to check (a product description, an email, ad copy, a caption) and a
`voice.md`. No `voice.md`: build one from the site first, or check against `references/ai-tells.md`
and the claim gate only, and say so.

Read `references/ai-tells.md`. Then go line by line and mark only what matters:

1. **Off-voice:** a line that breaks a trait or uses a "don't" word. Quote the rule.
2. **AI tells:** the patterns in `ai-tells.md`. In e-commerce copy the costly ones are
   the empty opener, the stacked adjectives, and the claim nobody can check.
3. **Claim gate:** any fact not in `store-facts.md`, the brief, or the site. "Ethically
   sourced" with no source is a flag, not a style note.
4. **Channel fit:** right length and pace for where it runs (see the channel row).

Deliver a table: line, problem, suggested rewrite. Lead with the three to five changes
that matter most; a draft with twenty small marks gets ignored. If the whole piece is
off, say so in one line and offer a rewrite in the voice instead of a markup.

A 3/10 check: "Make it more on-brand and engaging." An 8/10 check: "Line 2, 'Indulge in
the rich, bold flavour' breaks 'specific, not poetic' and has two tells (indulge, stacked
adjectives). Try: 'Dark chocolate and dried cherry. Roasted Tuesday, at your door
Friday.' (roast and ship days from store-facts)."

## Update mode

Copy the old file to `.history/voice.<YYYY-MM-DD>.md`, make the change, and show a
three-line summary of what moved. If the user's change contradicts the evidence
("make us sound luxury" on a store whose customers call it "my everyday coffee"), make
it, and say in one line what the customer read suggests.

## Output

```
## Brand voice: <store>
<date> · the voice every copy skill writes in

**In one paragraph.** <the Summary>

**Traits**
1. <X, not Y>: <rule>. "<corpus quote>" (<url>)
...

**Sample lines**
- Product page: ...
- Email subject: ...
- Meta ad, first line: ...
- Customer service, late order: ...

**What we changed from the site as it is.** <one to three lines, if any>

**Sources and assumptions**
<pages read with dates; reviews read; what was thin; owner answers if used>

**Files saved:**
- ./brand/voice.md (new | updated)

**What's next:** ...
```

In Check mode the deliverable is the table of changes and one line on the overall fit.
Add one line to `brand/assets.md` for each `voice.md` written or copy checked.

## What's next

- `/customer-voice`: if `customers.md` was missing, run it and refresh the "use" list
  with real customer words (~10 min)
- `/product-pages`: the first place the voice pays, on the hero products (~10 min)
- `/email-flows`: welcome and cart emails in the voice (~15 min)
- `/ad-creative`: Meta ad copy that sounds like the store, not like an ad (~10 min)
