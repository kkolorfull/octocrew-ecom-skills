last-verified: 2026-11-26 · ttl-days: 90 · refresh: open facebook.com/business/ads-guide/update/image/facebook-feed, /image/instagram-feed, /carousel/facebook-feed and /video/instagram-reels (add ?locale=en_US); transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes; transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness (check its change log); facebook.com/business/help/112167992830700 (learning phase); developers.facebook.com/docs/marketing-api/advantage-campaigns; facebook.com/ads/library (landing page text)

# Meta ads facts (as of the date above)

Load this when writing copy to length, sizing creative, checking policy, or writing the
test plan. Each line names its source and the date it was read. Meta changes these
often: if this file is past its TTL, re-check the lines you need first.

## Text recommendations

These are Meta's *recommended* lengths before the text gets cut or crowds the creative,
not hard limits. Longer primary text is allowed and gets truncated behind "See more".

| Placement and format | Primary text | Headline | Description | Source |
|---|---|---|---|---|
| Facebook Feed, image | 50-150 characters | 27 characters | not listed | Meta Ads Guide, image / Facebook Feed, read 2026-11-26 |
| Instagram Feed, image | 125 characters | 40 characters | not listed | Meta Ads Guide, image / Instagram Feed, read 2026-11-26 |
| Facebook Feed, carousel | 80 characters | 20 characters | 18 characters | Meta Ads Guide, carousel / Facebook Feed, read 2026-11-26 |
| Instagram Reels, video | 44 characters | not listed | not listed | Meta Ads Guide, video / Instagram Reels, read 2026-11-26 |

Working rule for one ad that runs on all placements: the first ~40 characters of the
primary text must carry the hook on their own (Reels shows little more), and the first
~125 must carry hook plus offer (Instagram Feed). A headline under 27 characters fits the
image placements listed; carousel headlines need 20 or fewer.

## Sizes and ratios

| Format | Ratio | Resolution | Other | Source |
|---|---|---|---|---|
| Image, Facebook / Instagram Feed | 4:5 | 1440 x 1800 | JPG or PNG, max 30 MB | Meta Ads Guide, read 2026-11-26 |
| Carousel, Facebook Feed | 1:1 | at least 1080 x 1080 | 2 to 10 cards; image max 30 MB; video max 4 GB | Meta Ads Guide, read 2026-11-26 |
| Video, Instagram Reels | 9:16 | 1440 x 2560 | MP4 or MOV; 0 s to 15 min; max 4 GB; captions and sound recommended | Meta Ads Guide, read 2026-11-26 |

Reels safe zone: keep at least 14% of the top, 35% of the bottom and 6% of each side
free of text, logos and key elements; the profile icon and call-to-action cover them.
Reels ads should not use licensed music (use original audio or Meta's Sound Collection),
face or camera effects, or product tags. (Meta Ads Guide, Instagram Reels, read
2026-11-26)

Default deliverable per concept: a 4:5 master for feeds and a 9:16 version for Stories
and Reels, built with the safe zone in mind. Carousels at 1:1.

## Ad policy hot spots for e-commerce

- **Personal attributes.** Ads must not assert or imply a person's race, ethnicity,
  religion, beliefs, age, sexual orientation, gender identity, disability, physical or
  mental health (including medical conditions), vulnerable financial status, voting
  status, union membership, criminal record or name. "You/your" is fine without a
  personal attribute. Meta's own examples: "Do you have diabetes?" is not allowed; "New
  diabetes treatment available" is. "Ready to upgrade your skin to look younger?" is not
  allowed; "Our new lotion and creams fight wrinkles like never before!" is.
  (transparency.meta.com, Privacy Violations and Personal Attributes, change log
  2024-06-27, read 2026-11-26)
- **Health, weight and cosmetics** (Health and Wellness policy, change log 2026-07-22,
  read 2026-11-26):
  - Dietary, health, weight loss or gain products, and cosmetic products or procedures,
    must target people 18 or older. Non-permanent beauty products (creams, makeup, hair
    products), general food and protein products, fitness products and teeth whitening
    are exempt from the age rule.
  - No statements of inferiority about appearance (negative terms or questions that
    attack someone's body, body parts or hygiene) for weight or cosmetic products.
  - Weight products: no close-up pinching fat; no claims that results come from wearing
    a product alone. When targeting 18+, ads may show people using a dietary product and
    its impact, and must clearly indicate the time taken to see noticeable results.
  - General cosmetic products and procedures may show before-and-after transformation
    when targeting 18+.
  - No claims to cure, heal or eliminate the listed incurable or terminal diseases
    (diabetes, cancer, psoriasis and others); symptom management claims are outside
    that rule.
  - No clickbait in a health or weight context: sensational or extreme claims, or
    promises of specific outcomes in a set time without qualifiers.
  - The change log lists versions dated 2024-12-26 and 2026-07-22; only the current one
    was read. Secondary sources say the earlier version banned weight-loss
    before-and-after images. Re-read the page before relying on either.
- **Claims law sits on top of Meta's rules.** Health, "eco" and "made in" claims also
  fall under consumer-protection rules in the store's market. The claim gate in the
  skill covers this: only claims the store can show proof for.

## Campaign setup basics

- Advantage+ sales campaigns are "the updated, streamlined versions" of Advantage+
  shopping campaigns, with the same automation (Advantage+ audience, budget and
  placements) and the option of more than one ad set per campaign. From Marketing API
  v25.0, Advantage+ shopping campaigns can no longer be created.
  (developers.facebook.com/docs/marketing-api/advantage-campaigns, updated 2026-06-17,
  read 2026-11-26)
- With audience and placements automated, the creative is the main lever the advertiser
  still controls. That is why a test batch of distinct concepts matters more than
  audience splits for a small store.
- **Learning phase.** Ad sets exit learning when delivery is stable, "usually ... after
  about 50 results in the week after the ad set's last significant edit"; otherwise
  delivery shows "Learning limited". Meta advises against editing during learning,
  against "high ad volumes" (many ads and ad sets learn less each), and for budgets large
  enough to get the results needed. (facebook.com/business/help/112167992830700, read
  2026-11-26)

## Meta Ad Library

Meta's text on the library's landing page (facebook.com/ads/library, loaded without a
login, read 2026-11-26) says it covers:

- all ads currently running across Meta technologies;
- ads about social issues, elections or politics from the past seven years;
- ads that ran anywhere in the EU in the past year;
- ads that ran in the UK in the past year and after 1 July 2025.

An ad appears within 24 hours of its first impression. So outside the EU and UK, a
stopped commercial ad drops out of the library: treat a missing ad as "not running
now", not as "never ran". Each result shows when the ad started running and whether it
has multiple versions (see the Ad Library facts file in `/competitor-watch`, which
checked the result cards on the same date).

## Not recorded here

Benchmarks for CTR, CPM, ROAS or hook rate. They vary by category, market and season,
and no source we found was both current and broad. If an owner asks, use their own
account history as the benchmark.
