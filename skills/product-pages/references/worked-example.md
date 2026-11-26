# Worked example: one product, one collection, one batch plan

Load when you want to see the finished shape before writing. Sample store: Loom & Lane
(fictional linen bedding store; fact sheet in `copy-anchors.md`).

## The input

Current page, `/products/stonewashed-linen-sheet-set`:

> **Stonewashed Linen Sheet Set**
> Our signature linen sheets, beautifully soft and made to last. Available in 6 colours.

17 words. Price $240 (Queen). Reviews widget: 4.7 from 96 reviews.

From `customers.md` (verbatim, with sources): "I sleep so hot, these are the first
sheets that don't feel sticky" (review, 5 stars); "was worried they'd be scratchy"
(review, 4 stars); "fitted sheet barely fits my 35 cm mattress" (review, 3 stars);
"$240 is a lot for sheets, so the trial sold me" (review, 5 stars).

Two things to notice before writing:

- The 3-star fit complaint at 35 cm, while the fact sheet says the fitted sheet fits up
  to 40 cm. Don't argue with the review. State the fact plainly and add "for deeper
  mattresses, choose Deep Fit" only if that product exists. It doesn't, so it goes on
  **To make this true**.
- "Scratchy" is the objection that stops first-time linen buyers. It goes near the top.

## The draft

**Title (H1):** Stonewashed Linen Sheet Set

**Opener:**
> 100% linen sheets, stonewashed so they're soft from the first night. Made for people
> who sleep hot: linen lets air through, so the bed doesn't trap heat.

**Labeled lines:**
> **In the set:** flat sheet, fitted sheet (fits mattresses up to 40 cm deep), two
> pillowcases. Queen shown; all sizes in the menu.
> **Feel:** slightly textured, not crisp. Stonewashing takes the stiffness out, and
> linen keeps getting softer with each wash.
> **Material:** linen from European flax. OEKO-TEX Standard 100 certified.
> **Try it for 60 nights.** Not for you? Send it back, washed is fine.
> **Delivery:** free over $150.
> **Care:** machine wash warm, tumble dry low or line dry. No ironing needed; the
> crumpled look is part of linen.

**Below the fold:** a short paragraph on why linen wrinkles and why that's fine, a size
chart, and the colours with the names shoppers will see on their screen.

**SEO title:** Stonewashed Linen Sheet Set, 100% European Flax | Loom & Lane
**Meta description:** Soft-from-the-first-night linen sheets for hot sleepers. Flat,
fitted (up to 40 cm) and two pillowcases. 60-night trial, washed returns accepted.

**To make this true**
- A Deep Fit fitted sheet would answer the 3-star fit reviews. Needs a product.
- "Gets softer with every wash" is safe as general linen knowledge; "softer after 10
  washes" would need a test the store has run.

**Claim check notes (in notes.md, not the deliverable):** every fact line traced to
`store-facts.md` or the product page; "linen lets air through" and "linen softens with
washing" are general material knowledge, kept general; "care" instructions taken from
the care label photo on the product page.

## Collection intro: `/collections/bedding`

> Linen bedding, stonewashed and ready to sleep on. Start with the Sheet Set if you run
> hot; add the Duvet Cover for the full bed. Every piece comes with a 60-night trial.

## Batch plan: which products first

From `<brand dir>/.snapshot/products.json` (written by `/start-here`) and `catalog.md`:

| Product | Words now | Hero? | Reviews | Priority |
|---|---|---|---|---|
| Stonewashed Linen Sheet Set | 17 | yes | 96 | 1 |
| Linen Duvet Cover | 22 | yes | 41 | 2 |
| Linen Pillowcase Pair | 12 | no, but in 30% of orders (owner) | 18 | 3 |
| Waffle Throw | 140 | no | 4 | later |
| Gift Card | 9 | no | 0 | skip |

Hero products with thin copy first; then thin products the owner says sell; then
everything else in collection order. Gift cards and sample packs need a line, not a page.
