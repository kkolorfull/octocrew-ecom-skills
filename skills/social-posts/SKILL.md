---
name: social-posts
description: Turns a store's products, reviews, customer quotes, how-to and care content, behind-the-scenes moments and blog posts into finished organic posts for Instagram (feed, carousel, Reels), TikTok, Pinterest, Facebook and, where they fit, X and Threads, laid out as a 2-4 week calendar. Every post is written out in full: caption, on-screen text, shot list, pin title and description. Use when the store needs a posting plan, has products but nothing to post, or wants to reuse content across channels.
when_to_use: what should I post, social media posts for my store, instagram posts for my products, tiktok scripts, reels ideas, pinterest pins, content calendar, a month of posts, turn my reviews into posts, turn my blog into social posts, posting plan for my shop, captions for my products, UGC style video script
argument-hint: "[weeks (2-4), channels, or a source: product, review file, blog URL, past post exports]"
metadata:
  octocrew:
    version: 0.1.0
    stage: traffic
    reads: [brand, store-facts, catalog, voice, customers, learnings]
    writes: [assets]
    optional-keys: []
---

# Social posts

A store's social feed is not a catalog. People follow and share posts that teach them
something, show them something real, or put words to what they already feel; the product
rides along. This skill turns what the store already has (products, reviews, care
guides, the roastery floor) into posts written out in full, scheduled across 2-4 weeks,
fitted to each platform. Done means a calendar and a file of finished posts a person
can film, design and upload without having to write anything. Ideas lists don't count.

## Context

If `./brand/` or `./brands/` exists, run
`python3 ${CLAUDE_SKILL_DIR}/../start-here/scripts/brand_context.py --for social-posts`
and use what it prints. If the script or python3 isn't available, read the brand folder
directly (`./brands/<name in ./brands/active>/`, else `./brand/`) and the files listed in
`reads:`. If there is no brand folder, work standalone and ask only for what the job
needs. Running `/start-here` first gives better results.

Ask once, together, only what changes the plan:
1. Which channels the store actually posts on, and how often it can realistically post.
   A plan the owner can't keep is worse than a smaller one.
2. Who films: owner on a phone, a team member, a creator, or nobody (then lean on
   carousels, pins and stills).
3. Their best posts, if they have them: insights exports or screenshots of the top 5-10
   by reach and saves or shares. Instagram, TikTok and Facebook pages are behind logins,
   so the skill can't read them. Say so if the owner has nothing to share, and work from
   the store instead.

If `learnings.md` has a social entry ("carousels with care tips got 3x saves, n=12
posts"), apply it and say in one line what changed.

## Phase 1. Find the raw material

Collect from the brand files and the public site, not from imagination:

- **Products:** hero products and bestsellers from `catalog.md`, with the detail that
  makes each one specific (Fernhill Coffee, sample store: tasting notes, origin, roast
  date on the bag; Loom & Lane, sample store: stonewashed linen, weights, care).
- **Customer words:** verbatim reviews and quotes from `customers.md` or the product
  pages. These are the best captions the store will ever get.
- **How-to and care:** brew guides, washing instructions, sizing, FAQs. Useful content
  is what gets saved.
- **Behind the scenes:** what the owner can film without staging: roasting, packing,
  sourcing, fabric samples, a mistake fixed.
- **Blog posts and emails:** each one usually holds 3-5 posts.
- **Store facts:** shipping, returns, guarantees. They go in captions as plain lines,
  and only if `store-facts.md` has them (the claim gate).

If the owner shared past posts, read them for patterns before writing: which topics,
formats and first lines got saves, shares and comments (not likes). Write down 2-3
patterns with their evidence and reuse them. Five posts is an anecdote; say so.

## Phase 2. Plan the mix

Load `references/social-platform-facts.md` now for formats, limits and what each
platform currently rewards. Check its date; if past the TTL, re-verify what you use.

Default mix over a 2-4 week calendar (change it for the store and say why):

| Content type | Share | Why it earns its place |
|---|---|---|
| Teach (how-to, care, choose-the-right-one) | ~35% | Gets saved and sent; builds the reason to buy here |
| Proof (reviews, customer photos, before/after use) | ~20% | Answers "is it good?" in someone else's words |
| Product in use (not on white) | ~20% | Shows scale, texture, the moment of use |
| Behind the scenes, people, process | ~15% | Makes a small store a someone, not a something |
| Direct offer or launch | ~10% | Earned by the rest; most posts don't sell |

Mediocre plans post product shots on white with "Shop now". They get little reach
because nobody shares a catalog page. Good plans would be worth following even if the
store sold nothing.

Platform roles, by default:

- **Instagram:** Reels for reach to non-followers, carousels for saves and teaching,
  single images for proof and launches, Stories (not planned here) for the daily.
- **TikTok:** reach. Native-feeling video, a hook in the first second, one idea per
  video. Product appears in use, not as an ad.
- **Pinterest:** search. Each pin answers a query people type ("pour over ratio", "how
  to wash linen sheets"), links to the page that answers it, and keeps working for
  months. Treat it closer to SEO than to social.
- **Facebook:** the same assets as Instagram, captions a little longer, community and
  older buyers. Rarely worth original content for a small store.
- **X and Threads:** only if the owner already talks there. Founder voice, short text,
  process notes. Skip them in the default plan.

Frequency default for a one- or two-person store: 3 Instagram posts a week (2 Reels, 1
carousel), the same videos posted to TikTok from a clean export (no other app's watermark), 5-10 pins
a week from the same material, Facebook mirroring Instagram. Less is fine; consistency
beats volume.

**One source, many posts.** Plan from sources, not from channels. A Fernhill brew guide
becomes: a Reel (the pour, timed), a carousel (ratio, grind, time, water temp, one slide
each), 3 pins (one per brew method, each linking to its section), a TikTok (the
mistake most people make), and a Facebook post with the full guide link.

## Phase 3. Write every post in full

Load `references/post-formats.md` for the structure of each format and worked examples.
The judgment that decides quality:

- **The first line or first second is the post.** On Instagram the caption cuts after a
  line or two; on TikTok and Reels people decide in about a second. Write the hook first,
  then everything else. A hook names a specific situation, a surprising detail or a
  visible result. "Good morning coffee lovers" isn't a hook.
- **On-screen text carries the video for people with sound off.** Write it as its own
  track, short lines, one idea per screen.
- **Shot lists a phone can do.** Each shot: what's in frame, the action, roughly how
  long. No drones, no studios, unless the owner has them.
- **Captions add, not repeat.** The video shows the pour; the caption gives the ratio
  and grind so the post is worth saving.
- **Proof posts quote exactly.** A review goes in word for word, with first name or
  initials and the source, and only with the store's right to use it (reviews published
  on the store's own site are usually fine; a customer's own photo needs their
  permission). Note which ones need permission.
- **The claim gate holds on social too.** "Roasted to order" only if the store says so.
  Claims the post wants but can't back go on the **To make this true** list.
- **Calls to action fit the post.** Teach posts ask for a save or a send. Proof posts
  point to the product. Only offer posts say "shop". Link in bio on Instagram; direct
  link on Pinterest and Facebook.
- **Hashtags:** a few specific ones, never a block. Instagram now caps them (facts
  file). Pinterest and TikTok lean on words in titles, descriptions and captions more
  than on tags.
- **Write in `voice.md`'s voice,** adjusted for the channel the way the voice file says.
  No exclamation marks unless the voice uses them; no labels above headlines.

## Phase 4. Quality check

Score every post against `references/social-anchors.md` (hook, usefulness, specificity,
platform fit, voice, claim gate). Rewrite anything under 7/10, at most three rounds.
Scores go in `notes.md`. The user sees finished posts and one line if a weakness stays.

Then check the calendar as a whole: no two near-identical posts in the same week; each
week has at least one teach and one proof post; every offer post sits after content that
earned it; every pin links to a real page that answers its title.

## What usually goes wrong for stores

- **Catalog posting.** Every post is a product on white with a price. The feed reads as
  an ad account nobody chose to follow.
- **Trend chasing without a link to the product.** A trending sound with nothing about
  coffee or bedding brings views from people who will never buy. A trend is worth it
  when the store's product fits it naturally.
- **Posting once everywhere.** The same horizontal image and caption on five platforms.
  One source, cut five ways, beats one post copied five times.
- **Judging on likes.** For a store, saves, sends, profile visits and link clicks say
  more about buying intent. Ask for those when reading results.
- **Discount fatigue.** Codes in every third post teach followers to wait for the next
  one. Keep offers rare and tied to a real event.
- **Plans nobody can film.** Twelve Reels a week for a store run by one person. The plan
  fails in week two. Size it to the hours the owner has, then cut 20%.

## Example: first week for the sample store

Fernhill Coffee, owner films on a phone, Instagram + TikTok + Pinterest (illustrative):

| Day | Channel | Format | Type | Source |
|---|---|---|---|---|
| Tue | Instagram, TikTok | Reel | Teach | Pour-over guide: fix a sour cup |
| Tue-Fri | Pinterest | 4 pins | Teach | Pour-over guide sections |
| Thu | Instagram, Facebook | Single image | Proof | Dana's review of Ethiopia Guji |
| Sat | Instagram, TikTok | Reel | Behind the scenes | Tuesday's roast, bagging, date stamp |
| Sun | Instagram | Carousel | Teach | How long whole beans stay fresh, and how to store them |

Week two repeats the shape with a different source (a new origin, the grinder guide),
and adds the month's one offer post if there is a real reason (a new roast, a
subscription price that the store actually offers).

## Output

Write to `./campaigns/social-<YYYY-MM-DD>/`:

- `calendar.md`: a table: date, channel, format, content type, source, post title.
- `posts.md`: every post in full, in calendar order.
- `notes.md`: patterns from past posts and their evidence, scores, assumptions.

Each post in `posts.md`:

```
### Tue 2 Dec · Instagram Reel · Teach
Source: Pour-over guide (blog), product: Ethiopia Guji
Hook (0-1s, on screen): Your pour over is sour because of this
Shot list:
1. (0-2s) Close-up: kettle pouring too fast, water flooding the filter
2. ...
On-screen text: ...
Voiceover or none: ...
Caption: ...
Hashtags: ...
Cover text: ...
Also post to: TikTok (same video, no watermark), Facebook (caption below)
Needs: permission from <customer> to use photo | none
```

Pins: title, description, board, link, image text. Carousels: slide-by-slide text plus
the image on each slide.

Deliverable shape follows `_system/output-format.md`: the calendar first, then the posts,
then "Sources and assumptions", files saved and what's next. Add one line to
`assets.md` for the batch.

## Handing off to a scheduler

The free path is posting by hand from `posts.md`. If the owner uses Buffer (we use it;
cost and limits in `TOOLS.md`) and the agent has a Buffer connection,
the skill may load the posts into Buffer as drafts or ideas only, after the owner says
which channels, and say exactly what was added. It never queues, schedules or publishes
a post and never connects or changes channels. A person reviews, attaches the final
media and schedules.

## What's next

- `/customer-voice`: if proof posts ran short of real customer words, this fills
  `customers.md` with them (~10 min)
- `/seo-content`: Pinterest and teach posts work best when they point to a real guide
  on the site (~20 min)
- `/ad-creative`: posts that earn unusual saves or shares are the first candidates for
  paid tests (~15 min)
- `/weekly-store-report`: shows whether social traffic reaches product pages and orders,
  not just likes (~10 min a week)
