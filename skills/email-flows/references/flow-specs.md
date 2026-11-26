# Flow specs

Load this when writing a flow. Each flow: what it's for, trigger, filters, exit, timing,
email count, what each email does, and a worked example for a sample store. Timings are
defaults that work for most small stores; change them when `learnings.md` or the
store's own data says otherwise, and say so.

Platform terms below follow Klaviyo (metric-triggered flows, flow filters, smart
sending). Other platforms have the same parts under other names.

Sample stores (fictional): **Fernhill Coffee**, whole-bean coffee and subscription,
Shopify, about 40 products, $16-$24 bags. **Loom & Lane**, linen bedding, $180-$320 sets.
Facts used in examples come from the sample `store-facts.md` in `/start-here`: free US
shipping over $35, 30-day returns on unopened bags, roasted to order and ships within 48
hours, 4.8 average from 1,240 reviews. A real store's copy uses only its own facts.

---

## Shared rules for every flow

- **Exit on purchase.** Every flow except post-purchase ends when the person places an
  order. In Klaviyo, a flow filter "Placed Order zero times since starting this flow".
- **Smart sending on** for marketing flows (stops two emails landing within hours),
  **off** for abandoned checkout email 1 (time matters more).
- **One flow per moment.** Checkout beats cart beats browse. If someone is in the
  checkout flow, cart and browse flows exclude them.
- **Mark transactional vs marketing correctly.** Order confirmations and shipping
  notices are transactional (sent from the store platform). Everything here is marketing:
  it needs consent and a working unsubscribe.

---

## 1. Abandoned checkout

**For:** people who reached checkout and entered an email, then left. The warmest
audience the store will ever email.

- Trigger: Started Checkout
- Filters: Placed Order zero times since starting flow; not in flow in the last 7 days
  (stops a repeat checkout from restarting it the same week)
- Exit: placed order
- Emails: 3. Timing: 1 hour, 24 hours, 72 hours (default)
- SMS: one text at 2-4 hours for SMS subscribers, instead of nothing, never in addition
  to a same-hour email

What each email does:
1. **Reminder.** Show the exact items, price, the one fact that removes the most common
   doubt (shipping threshold, delivery time, returns). No discount.
2. **Proof.** One or two real reviews of that product or the store, and the answer to
   the top objection from `customers.md`.
3. **Last call.** Short. If the owner approved an incentive, it goes here, single use,
   with an expiry. If not, restate the guarantee and stop.

Worked example, Fernhill Coffee:

**Email 1 · 1 hour**
Subject: Your coffee is still in the cart
Preview: Roasted when you order, at your door a few days later.

> You were picking out Ethiopia Guji. It's still here.
>
> We roast to order and ship within 48 hours, so the bag you get was roasted days
> before it reaches you, not months.
>
> [Product block: Ethiopia Guji, 12 oz, whole bean, $19]
>
> Shipping is free on orders over $35. Two bags gets you there.
>
> Button: Finish my order

**Email 2 · 24 hours**
Subject: "Best Guji I've had outside a café"
Preview: 1,240 reviews, 4.8 average. Here's one.

> A note from someone who ordered last month:
>
> "[verbatim review from the product page, with first name and date]"
>
> If you're not sure about grind: we sell whole bean, so it stays fresh for weeks. If
> you don't have a grinder, reply to this email and we'll tell you what we'd do.
>
> Button: Back to my cart

**Email 3 · 72 hours**
Subject: Last reminder about your cart
Preview: After this we'll stop asking.

> Your Guji is still waiting. Unopened bags can come back within 30 days if it's not
> for you.
>
> Button: Finish my order

**SMS · 3 hours**
> Fernhill Coffee: your Ethiopia Guji is still in your cart. Free shipping over $35. [link] Reply STOP to opt out

Why it works: email 1 answers the cost question (free shipping threshold), email 2 the
trust question (real review), email 3 the risk question (returns). No discount spent.

---

## 2. Abandoned cart

**For:** people who added to cart but never reached checkout. Only works when the store
sends an Added to Cart event to the ESP. Check that the event exists and has recent
activity (in Klaviyo: Analytics > Metrics) before writing the flow.

- Trigger: Added to Cart
- Filters: Started Checkout zero times since starting flow; Placed Order zero times
  since starting flow; not in flow in the last 7 days
- Emails: 2. Timing: 2-4 hours, 24 hours
- Content: lighter than checkout. They were browsing, not buying. Email 1 reminds and
  shows the item; email 2 adds one review or a "pairs well with" suggestion.

If the store only has one of the two cart flows, build abandoned checkout first.

---

## 3. Welcome series

**For:** new subscribers who haven't bought. The flow introduces the brand and gets the
first order. Split it by whether they've bought: buyers leave after email 1.

- Trigger: Added to List (the newsletter or popup list)
- Filters: Placed Order zero times since starting flow (after email 1)
- Emails: 3-5 over 7-10 days. Default: day 0, day 2, day 4, day 7
- Email 1 delivers whatever the signup promised, at once

What each email does (default, adjust to the store):
1. **The promise kept.** The code or the guide they signed up for, then one sentence of
   who you are and one product to start with.
2. **Why this store.** The thing that's different, shown not claimed: Fernhill shows the
   roast date on the bag; Loom & Lane shows the stonewashed linen up close.
3. **Proof.** Reviews, the bestseller, what customers in `customers.md` say first.
4. **Help choosing.** A quiz, a fit or size guide, a starter set.
5. **Reminder** if there was a code: when it expires. If there wasn't: the bestseller
   and the guarantee.

Worked example, Loom & Lane email 2 (no discount version):
Subject: Why our linen feels better after the tenth wash
Preview: It's washed before it reaches you, so it starts soft.

> Most new linen feels stiff. Ours is stonewashed before it ships, so the first night
> feels like the fiftieth.
>
> [Image: close-up of the duvet cover's weave]
>
> If it's not right, you have [return window from store-facts.md] to send it back.
>
> Button: See the bedding sets

The discount call is in SKILL.md. Write the decision at the top of the welcome flow file:
"Discount: none. Reason: low-price consumable with sitewide sales four times a year;
free shipping on first order instead (owner to confirm)."

---

## 4. Browse abandonment

**For:** identified visitors (known email from an earlier click or signup) who viewed a
product and left. Lowest intent of the abandonment flows; keep it short.

- Trigger: Viewed Product
- Filters: Added to Cart zero times since starting; Placed Order zero times since
  starting; not in this flow in the last 14-30 days; exclude anyone who bought that
  product in the last 30 days
- Emails: 1-2. Timing: 2-4 hours, then 48 hours
- Content: "Still thinking about X?" plus the one detail that helps choose (roast level,
  tasting notes, thread count, size), and one or two similar products. No discount.

---

## 5. Post-purchase

**For:** buyers. This flow builds the second order, the review count and fewer returns.
Split by first-time vs repeat buyer: a tenth-order customer doesn't need the brand story.

- Trigger: Placed Order (or Fulfilled Order for timing tied to delivery)
- Filters: by product or collection where the content differs; first-time vs repeat
- Emails, first-time buyer, default:
  1. **Thank you** (day 0-1): plain, from a person, what happens next. Not a receipt;
     the platform sends that.
  2. **How to use** (on delivery, roughly day 3-5 after fulfillment): the one thing that
     makes the product work. Fernhill: grind and brew ratio for that roast. Loom & Lane:
     the first wash.
  3. **Review ask** (after they've used it: about 10-14 days for coffee, 21-30 days for
     bedding): one question, link straight to the review form. If the review app sends
     its own request, don't double it; pick one.
  4. **Cross-sell or replenishment** (see below).

### Replenishment: time it to the use-up time

For consumables, the reorder email goes out a few days before the product runs out.
Work out the use-up time from the product, not from a template:

- Fernhill 12 oz bag, about 340 g. At two cups a day and about 15-17 g a cup, a bag
  lasts roughly 10-11 days; at one cup a day, about three weeks. (Illustrative: brewing
  habits vary.)
- Default: send at the shorter estimate minus 3 days, then a second at the longer
  estimate. If the store sells a subscription, the reorder email offers it as the main
  button: "Get this bag every three weeks".
- Better than any estimate: the store's own median days between first and second order
  for that product. Ask for it, or read it from an order export. Use the median, not the
  mean; a few very slow reorderers drag the mean out.

Skip replenishment for subscribers (they already get it) and exclude anyone who has
reordered since.

### Cross-sell

For non-consumables, the follow-up is what goes with it, chosen from what buyers
actually buy together (order export) rather than from the same collection. Loom & Lane:
duvet cover buyers often add pillowcases; send at 30-45 days, after the review ask.

SMS in post-purchase: delivery and replenishment reminders only, for SMS subscribers.

---

## 6. Win-back

**For:** customers who bought and went quiet. "Quiet" depends on the product's cycle.

- Trigger: date-based or segment entry: last order more than about 2-3x the store's
  median days between orders (Fernhill, roughly 60-90 days; Loom & Lane, 9-12 months).
  Illustrative ranges; use the store's own numbers when available.
- Filters: has placed at least one order; placed nothing since entering; not a current
  subscriber
- Emails: 2-3 over 2-3 weeks
  1. What's new or what they liked (their last product, if still sold)
  2. Social proof or a reason to come back (new roast, restock)
  3. The offer, only if the owner approves one, with expiry

A win-back discount is the one place a code is often worth testing. Even then, test it
against no code on half the segment before making it permanent.

---

## 7. Sunset

**For:** subscribers who haven't engaged in a long time. Mailing them hurts placement
for everyone else on the list.

- Trigger: segment entry: no clicks (and no non-Apple-privacy opens) in about 120-180
  days, received at least 10 emails in that time, not purchased in that time
- Emails: 1-2: "Do you still want these?" with one button to stay subscribed
- After: people who don't click are suppressed from marketing sends (the owner does this
  in the platform; the skill writes the instructions, not the change)

Because Apple Mail Privacy Protection can register opens nobody made, define engagement
by clicks, purchases and non-privacy opens. Otherwise iPhone users never sunset.

---

## Timing changes that are usually worth testing

Only one change per flow at a time, and only when the flow gets enough recipients to
read a result in a few weeks (say a few hundred per variant, illustrative). Otherwise
keep the defaults; small samples produce confident nonsense.

- Abandoned checkout email 1 at 30 minutes vs 1 hour vs 4 hours
- Welcome: discount vs free shipping on first order
- Replenishment: estimate-based vs median-reorder-based timing
- Review ask: day 10 vs day 21 for slow-to-use products
