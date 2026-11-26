# Reading competitors

Load before synthesis. Part 1 is the judgment: prices, offers, ads, complaints. Part 2 is
the layout of `brand/competitors.md` that reruns diff against. All store and competitor
names are fictional sample stores; numbers are illustrative.

## Part 1. Judgment

### Prices: compare like for like

- **Per unit, always.** Fernhill sells 12 oz bags; Saltmarsh sells 250 g; Northpaw sells
  2 lb. Convert to price per 100 g (or per oz, if the market thinks in ounces) before
  saying anyone is cheaper.
- **Subscription vs one-off.** Compare subscription to subscription. A competitor's
  "from $14" is often the subscription price of the smallest size.
- **Landed price.** Price plus shipping at a typical basket. A $2 cheaper bag with $6
  shipping under a $50 threshold is more expensive for a one-bag buyer. Compute it for one
  typical order (the store's median order, if known; otherwise one hero product).
- **Price position, not price war.** The useful output is where the store sits (floor,
  middle, top) and whether its page justifies the position. A store priced at the top
  that never says why loses to the middle; matching the floor is rarely the answer for
  a small brand.

### Offers: what they signal

- **A permanent first-order discount** (a popup percentage that's there every visit) is part of
  the price, not a promotion. Buyers in the category learn to expect it.
- **Constant sitewide sales** usually mean the list price is a fiction or the brand is
  pushing volume. Note it; don't copy it.
- **Free gift or free shipping thresholds** show what basket size the competitor wants.
  A threshold just above one bag's price is a nudge to a second bag.
- **Subscription perks** (discount, free shipping, a gift on the third order) show where
  they fight for retention. Compare the cancel terms too; friction there is the most
  common complaint in subscription categories.

### Ads: what the library can and can't tell you

- **Age is the best public signal.** An ad still running after many weeks is probably
  paying for itself; advertisers stop losers. It is a proxy, not proof: some ads run
  long on a small budget, retargeting ads often run for months, and an ad can be
  relaunched with a new start date.
- **Versions show testing.** "Multiple versions" or several near-identical ads with
  different first lines means the advertiser is testing that concept. A concept that
  keeps getting new versions is one they believe in.
- **Count of active ads is not spend.** Thirty active ads may be a catalogue feed with
  little budget. Don't rank competitors by ad count.
- **Read the hook, the offer and the landing page together.** The first line of text
  and the first second of video say which pain or outcome they lead with. The landing
  page says whether they send cold traffic to a product, a quiz or a discount page.
- **What to record per ad:** Library ID, start date, format, versions yes/no, first line
  verbatim, offer, landing page. Group them into concepts (two to five per competitor).
- **Gaps are the useful part.** If every competitor leads with origin and taste, and
  customers talk about freshness and the roast date, that silence is the store's angle.

### Complaints: which are openings

- **An opening is a complaint the store can honestly answer.** "Couldn't cancel" on a
  competitor is an opening only if the store's own cancel path is easy and stated.
- **Recurring beats dramatic.** One furious review is a story; twelve "arrived stale"
  reviews over six months is a pattern.
- **Service complaints** (late, damaged, refunds) are openings for the store's terms and
  proof (delivery promise, review count about delivery), not for attacking the
  competitor. Never name a competitor in ad copy without legal advice; win on the
  store's own facts.
- **Product complaints** (too bitter, pills, shrinks) are openings for product-page copy
  that answers them directly, if the store's product truly does better and reviews show
  it.

### First-screen promise

Write the headline verbatim. Then ask: does it say why to buy here, or only what the
store is? If three competitors say "Specialty coffee, delivered" and one says "Roasted
the day it ships", the last one has a position. Note which proof sits above the fold:
review count, delivery promise, a guarantee.

### Common failures

- Comparing the store's best product with a competitor's entry product.
- Reporting a Black Friday price as the competitor's new price.
- Treating a competitor's claims ("ethically sourced", "#1 rated") as facts. Record them
  as their claims, with the URL.
- A "where to win" list that the store can't back. Each item cites store-facts or sits on
  To make this true.
- A twelve-row table nobody reads. Three to six competitors, fixed columns.

## Part 2. competitors.md layout

Reruns diff these sections. Keep the headings and columns.

```markdown
# Competitors: Fernhill Coffee
Checked 2026-11-26 · market: US · Ad Library: country US, all ads, active, exact-phrase
brand search, advertiser cards only · previous check: 2026-11-19

## Roster
| Competitor | URL | Why on the list | Platform |
|---|---|---|---|
| Saltmarsh Coffee | saltmarsh.example | named in 6 reviews | Shopify |
| Northpaw Coffee Club | northpaw.example | largest subscription in searches | other |
| Quarry Lane Roasters | quarrylane.example | same price band, runs Meta ads | Shopify |

## Comparison
| Store | Hero product, price (per 100 g) | Subscription terms | Free shipping from | Returns | Offer now | First-screen promise | Active Meta ads (oldest start) | Top complaint |
|---|---|---|---|---|---|---|---|---|
| Fernhill | House Blend 12 oz $17 ($5.00) | 10% off, skip or cancel in account | $35 | 30 days, unopened | none | "Roasted the day it ships" | 4 (2026-08-02) | late bags in Nov |
| Saltmarsh | House 250 g $14 ($5.60) | 15% off, cancel by email | $40 | none on food | BF 20% sitewide | "Small-batch specialty coffee" | 9 (2026-05-14) | "cancel took 3 emails" |

## Ads
| Competitor | Library ID | Started | Format | Versions | First line (verbatim) | Offer | Landing page | Status |
|---|---|---|---|---|---|---|---|---|
| Saltmarsh | 1234567890 | 2026-05-14 | video | yes | "Your coffee is older than you think." | none | /pages/fresh | active |

## Offers, shipping, returns, subscription
<one block per competitor, each line with URL and date>

## Review complaints
<per competitor: 3-5 verbatim complaints, source, date, count where possible>

## Where Fernhill can win
1. <gap> — <evidence> — <what to say or change> — backed: <store-facts line> | To make
   this true: <what it takes>

## To make this true
- <claim> — <what the store would need>

## Watch list
- <item> (first seen <date>)

## Change log
- 2026-11-26: Saltmarsh started BF 20% sitewide; Quarry Lane House Blend $16 -> $17;
  2 new Northpaw ads, 1 stopped.
```

The change log is append-only; each rerun adds one entry of two or three lines.
