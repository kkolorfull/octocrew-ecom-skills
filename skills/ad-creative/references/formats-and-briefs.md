# Formats, briefs and prompts

Load this when turning angles into ads. One section per format: what it's for, the brief
template, and what goes wrong. Then the rules for image and video prompts. Sizes and
text lengths are in `meta-ads-facts.md`.

## Which format for which angle

| Format | Best for | Weak for |
|---|---|---|
| Static image | One clear idea: a mechanism, a number, a quote, an offer | Anything that needs a sequence or a demo |
| Carousel | Range (several products), steps, "3 reasons", comparisons | A single emotional idea |
| UGC-style video | Objections, first-use reactions, the "I didn't expect" story | Precise specs; luxury positioning that needs control |
| Founder / product demo | Mechanism, craft, proof you can film | Stores with no one willing to be on camera |
| Offer ad | Warm audiences, launches, real deadlines | Cold audiences who don't know the product yet |
| Review / proof ad | Overcoming doubt, social proof, high-consideration items | Brand-new products with few reviews |

## Static image

```
Ad id: A1-S1
Angle: <angle name>
Message in one line: <what the viewer should take away>
Visual: <the product, the setting, the one thing in focus>
On-image text (max ~7 words, outside the Reels safe zone): <text>
Brand name or logo: <where; must be readable at phone size>
Product accuracy: <colour, label, pack size, what must match the real product>
Source photos: <which of the store's own product photos to use or base it on>
```

What goes wrong: too much text on the image; a lifestyle photo where the product is
too small to recognise; a different pack size or colour from what the store ships.

## Carousel

```
Ad id: A2-C1
Angle / sequence logic: <why this order>
Card 1 (the hook card; must work alone): visual + headline
Cards 2-5: visual + headline each (headlines short; see facts file)
Last card: offer or next step
Primary text: <one text for the whole carousel>
```

What goes wrong: card 1 is a logo or a title card, so nobody swipes; cards that don't
build on each other; a different product on each card with no reason to compare.

## UGC-style video script

UGC-style means filmed to look like a customer's phone video. It does not mean
pretending to be a customer.

```
Ad id: A1-V1   Length: 20-40 s   Ratio: 9:16
Who is on camera: <a real customer who agreed, a creator who is paid and disclosed,
  or the founder; never an actor or AI avatar presented as a real buyer>
Hooks (three, for the same body):
  H1 spoken: ...
  H2 visual: ...
  H3 on-screen text: ...
Body:
  0-3 s   hook (one of the three)
  3-10 s  the problem in their words
  10-25 s the product in use; the one detail that proves the claim
  25-35 s the result they noticed; the objection answered
  last 3 s next step (said and on screen)
Captions: burned in, sound-off readable
Shot list: see below
Disclosure: <"paid partnership" label, or note that the speaker is staff/founder>
```

## Founder or product demo

```
Ad id: A2-V2   Length: 15-45 s
The one thing to demonstrate: <the mechanism, filmed for real>
Proof in frame: <roast date on the bag, the wash test, the stitch count>
Script: hook line → what you're about to see → the demo → why it matters → next step
```

What goes wrong: a founder reading a script about "passion"; a demo that cuts away at
the moment of proof.

## Offer ad

```
Ad id: A3-O1
Offer: <exactly as on the site, with terms>
End date: <real date, or none; never a fake countdown>
Product shown: <the item the offer applies to>
Headline: <the offer in plain words>
```

What goes wrong: an offer that isn't live on the landing page; urgency the store
doesn't enforce. Both cost trust and, on repeat, ad account quality.

## Review / proof ad

```
Ad id: A1-R1
Review used: <verbatim text, reviewer's first name or initials as shown on the site,
  date, link to where it's published>
Permission: <published publicly by the reviewer on the store or a review platform; for
  a photo or video of the customer, written consent>
Visual: <the review as text on a plain card, or the product with the quote>
```

Never: edit a review's meaning, combine two reviews into one, or invent a reviewer.
Shortening with "..." is fine if the meaning stays.

## Shot lists

Every video and every photo-based static gets a shot list a person can film with a
phone in one session. Per shot: number, what's in frame, the action, angle and
distance, duration (video), and the must-have detail.

Example, Loom & Lane (sample store) linen sheet demo, 9:16:

| # | Frame | Action | Angle | Duration | Must show |
|---|---|---|---|---|---|
| 1 | Unmade bed, morning light | Hand pulls back the duvet | High, wide | 2 s | The sheet's texture |
| 2 | Sheet corner | Fingers rub the fabric | Macro | 2 s | The weave |
| 3 | Care label | Hold steady | Close | 1.5 s | "100% linen" readable |
| 4 | Made bed | Person sits on the edge | Eye level, mid | 3 s | Product colour true to the site |
| 5 | Packaging | Box opened on the bed | Top-down | 2 s | Brand name readable |

## Image and video prompts

We use Gemini image models for product scenes and Higgsfield for short video (see
`TOOLS.md` at the pack root). Prompts are drafts for a person to run; the skill never
spends credits on its own.

**Rules for every prompt:**

1. **Start from the real product photo.** Use image-to-image or reference-image mode
   with the store's own photo. A text-only prompt invents a product that doesn't exist:
   wrong label, wrong colour, wrong pack. Use the generated scene; keep the product
   from the photo.
2. **The product stays accurate.** Name what must not change: label, colour, shape,
   size relative to hands or furniture, pack count. Check every output against the real
   product before it goes in a brief. If it drifted, discard it; don't fix it in text.
3. **Brand name readable.** On the pack, at phone size. If the model garbles the text,
   composite the real packshot over the scene instead.
4. **No fake customers posing as real reviewers.** AI-generated people may appear as
   models in a lifestyle scene. They never deliver a testimonial, hold a "my review"
   caption, or get a name. Reviews come only from real, published reviews.
5. **No results the product can't produce.** No generated before-and-after, no
   idealised bodies for a body-related product, no fake lab or test scenes.
6. **Match the brand look.** Light, palette, props and setting from `voice.md` or the
   store's own photography. One look across the batch.

**Prompt template (image):**

```
Reference image: <store photo file>
Keep exactly: <the product: label, colour, shape, pack>
Scene: <setting, surface, time of day, light direction>
Composition: <where the product sits; space left for text; 4:5 or 9:16>
Style: <photographic, natural light, like the store's own photos>
Avoid: <text other than the label, extra products, hands with wrong finger count>
```

Example, Fernhill Coffee (sample store):

```
Reference image: fernhill-ethiopia-guji-front.jpg
Keep exactly: the kraft bag, the green label with "Fernhill" and "Ethiopia Guji",
  the printed roast date panel, bag size relative to the mug
Scene: wooden kitchen counter, early morning side light from a window on the left,
  a ceramic pour-over dripper and one white mug
Composition: bag in the right third, label facing camera, upper 30% clear for text, 4:5
Style: natural photograph, soft shadows, muted warm tones like the store's site
Avoid: extra text, other brands, steam effects, coffee beans scattered everywhere
```

**Video prompt (Higgsfield or similar):** the same "keep exactly" block, plus one camera
move, one action, the duration and the ratio. Short clips (3-6 s) to cut into a real
edit hold the product better than one long generated clip.
