# Topic map for a store

Load in Phase 2. How to group what shoppers search into pieces worth writing, and how
to tie each piece to the products and collections it should sell.

## The five intents that pay for a store

| Intent | What the searcher wants | Example (Fernhill Coffee) | Example (Loom & Lane) | Lands on |
|---|---|---|---|---|
| Buying guide | Help choosing within a category | how to choose coffee beans for pour over | how to choose linen sheets | Guide, linking to 3-6 products |
| Comparison | A or B, with a verdict | light vs dark roast; whole bean vs ground | linen vs cotton sheets; linen vs percale | Comparison article, then the collection |
| Best X for Y | A pick for a situation | best coffee for french press | best sheets for hot sleepers | Short guide or a strong collection page |
| How to use / care | Getting value from what they bought or might buy | how to store coffee beans; pour over ratio | how to wash linen sheets; do linen sheets shrink | Care or how-to article, linked from product pages |
| Gift guide | A safe gift in a budget | coffee gifts for dad; coffee subscription gift | linen gifts for a wedding | Seasonal guide or gift collection |

`suggest.py` tags phrases roughly as comparison, gift, best-for, care-and-use,
question, use-case and buying. The tags are a first sort; read the phrase and move it if
the tag is wrong.

## What a phrase is worth

Score each candidate cluster, roughly, on three things:

1. **Closeness to a product.** "best sheets for hot sleepers" sits one click from a sheet
   set. "history of linen" doesn't. Close topics first.
2. **Evidence people search it.** Search Console impressions (the only free volume
   signal), several autocomplete variants of the same idea, questions in reviews and
   customer emails. One autocomplete hit is weak evidence; five variants is decent.
3. **Can the store answer better than what ranks?** Look at the current top results. If
   they are big publishers' review roundups, a small store wins with first-hand detail
   (its own roasting log, its own wash tests) and a narrower angle, not by out-listing them.

Drop: topics no product answers; topics where the store would have to recommend other
brands to be honest (that's a review site's job); brand-name searches for brands the
store doesn't carry.

## Clusters, not keywords

Group phrases that one good page would answer. "do linen sheets shrink", "can you dry
linen sheets", "how to wash linen sheets" and "linen sheets care" are one article: "How
to wash linen sheets (and keep them from shrinking)". Writing four pages for them splits
the effort and the links. Google's own guide says not to write a page per query variant.

Rule of thumb: if the answer to phrase B is a section of the answer to phrase A, they're
one page.

## Mapping to the store

Each cluster gets:

- **Target page**: new article, an existing article to update, or a collection page to
  improve (sometimes the best answer to "best linen sheets for hot sleepers" is a better
  collection intro plus a filter, not a blog post).
- **Products and collections to link**: the 2-6 the piece should send people to, by
  handle from `catalog.md`.
- **The fact the piece needs**: what first-hand detail makes it better than what ranks
  (roast dates, a wash test, the store's own measurements). If the store has nothing, the
  piece is commodity content; say so and lower its priority.

## Search Console export

If the owner shares Search Console (Performance > Search results > Export, the Queries
file), use it before autocomplete:

- Queries with impressions but position worse than about 10 and no page clearly aimed at
  them: write or improve that page first. Google already associates the store with them.
- Queries landing on the home page that are really about a product type: the collection
  page should be answering them.
- Pass the file to `suggest.py --gsc` so autocomplete phrases the store already shows for
  are marked.

## Plan shape

Ten to twenty pieces, ordered. Each row: cluster name, intent, the phrases it covers,
evidence (GSC impressions or autocomplete variants), target page, products to link, the
first-hand fact it needs, priority. Write the first two in full; the rest wait for the
owner's go.

## Example rows (Loom & Lane, illustrative)

| # | Piece | Intent | Covers | Evidence | Links to | Needs |
|---|---|---|---|---|---|---|
| 1 | Linen vs cotton sheets: which is cooler | comparison | linen vs cotton sheets, are linen sheets cooler, linen or cotton for hot sleepers | 7 autocomplete variants; GSC 1,204 impressions at position 14 (illustrative) | sheet set, duvet cover | Store's own note on fabric weight per m² |
| 2 | How to wash linen sheets | care | how to wash, do they shrink, can you dry, iron | 11 variants; question in 6 reviews | sheet set, care page | Store's care label and returns data on shrinkage, if any |
| 3 | Linen wedding gifts | gift | linen gifts for wedding, gift for couple bedding | 4 variants; seasonal | gift collection | Gift wrap and delivery cutoffs from store-facts |
