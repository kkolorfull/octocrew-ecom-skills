# Octocrew e-commerce skills

Twelve free ecommerce marketing skills for Claude Code, Codex, Cursor and other AI agents:
product pages, store audit, SEO, AI shopping visibility, Meta ads, email flows, social
posts and a weekly store report. For Shopify, WooCommerce and other online stores.

The basics every store should have automated by now, done properly. Every skill works with
your agent's own web access and the exports you already have. MIT licensed.

Made by Alina Uvarova ([@uvallie](https://github.com/uvallie)) from
[Octocrew](https://octocrew.ai).

## Install

Any agent that reads skills (Claude Code, Codex, Cursor and others):

```bash
npx skills add octocrew-ai/octocrew-ecom-skills
```

Claude Code plugin:

```
/plugin marketplace add octocrew-ai/octocrew-ecom-skills
/plugin install octocrew-ecom@octocrew-ecom-skills
```

Then type `/start-here` and give it your store's URL. It reads the catalog, policies,
reviews and first screen, writes the brand files every other skill uses, names the three
fixes worth making first, and tells you which skill to run next.

## The skills

| Stage | Skill | What it does |
|---|---|---|
| Foundation | `start-here` | Reads the store, writes the brand files, ranks the first three fixes and routes you |
| | `brand-voice` | Finds how the store sounds, so every page, email and ad sounds like it |
| | `customer-voice` | Collects what customers actually say: pains, wants, objections, the exact words |
| | `competitor-watch` | Prices, offers, shipping, returns and live ads of the stores you compete with |
| Store | `product-pages` | Product titles, descriptions and collection pages that answer the buying questions |
| | `store-audit` | What stops visitors buying, plus the technical basics: schema, indexing, AI crawlers, speed |
| Traffic | `seo-content` | Topics from free search data, then buying guides and articles that link to products |
| | `ai-shopping-visibility` | Checks whether ChatGPT, Perplexity and Google's AI recommend your products, and what to fix |
| | `ad-creative` | Meta ad angles, copy, creative briefs and a test plan, after a look at what the category runs |
| Retention | `email-flows` | Welcome, cart, browse, post-purchase and win-back flows, plus a deliverability check |
| | `social-posts` | Finished posts and a calendar from products, reviews and content |
| Numbers | `weekly-store-report` | Reads the week's exports, says what changed and why, and ranks what to do next |

## How they work together

The skills share one folder, `./brand/`:

| File | What it holds | Written by |
|---|---|---|
| `store-facts.md` | Shipping, returns, guarantees, review counts, each with its source | `/start-here` |
| `catalog.md` | What you sell and at what price | `/start-here` |
| `voice.md` | How you sound | `/brand-voice` |
| `customers.md` | Your customers' own words | `/customer-voice` |
| `competitors.md` | Who you compete with | `/competitor-watch` |
| `learnings.md` | What the data proved | `/weekly-store-report` |

The email skill writes in the voice the brand skill found. The product pages answer the
objections the customer skill collected. The weekly report's lessons show up in the next
ad batch. Running several stores? Say "new store" to `/start-here` and each one gets its
own folder.

## Rules every skill follows

- **Only true claims ship.** Copy uses facts from your site, your reviews, your fact
  sheet or a cited source. A stronger idea you can't back yet goes on a "To make this
  true" list, with what it would take.
- **Read and draft only.** No skill publishes, sends, launches or spends. You stay the one
  who ships.
- **Facts carry a date.** Platform rules and benchmarks live in dated files that expire.
  CI fails when one goes stale, and the skill re-checks before relying on it.
- **Checked before handover.** Copy is scored against examples of weak and strong work,
  and rewritten until it passes.
- **Free first.** Every skill finishes its job without a paid tool.

## Tools

The skills name the tools we use at the step where they help, after the free way. The
full list, with costs and the keys each one needs, is in [TOOLS.md](TOOLS.md).

## FAQ

**What is an agent skill?**
A folder with instructions, reference files and small scripts that an AI agent loads when
the task matches. You ask "write the welcome flow for my store" and the agent follows the
`email-flows` skill instead of improvising.

**Which agents does this work with?**
Claude Code (as skills or as a plugin), Codex, Cursor and any agent that reads the
`SKILL.md` format. Install with `npx skills add` or the Claude Code plugin commands above.

**Does it work with Shopify?**
Yes. The skills read any public store page, Shopify and WooCommerce included. The weekly
report reads Shopify, GA4, Meta Ads, Klaviyo and Search Console exports. No store app or
API key is needed to start.

**Do I need paid tools?**
No. Every skill finishes its job with free data first. [TOOLS.md](TOOLS.md) lists the
paid tools that help at specific steps, with costs.

**Will it publish anything or spend money?**
No. The skills read and draft. You review and ship.

**How do I start?**
Install, then run `/start-here` with your store's URL.

## Work with us

The skills are free. If you want more than the skills:

- **Have it run for you.** Octocrew agents run this work every week inside your
  team's tools, with your approvals. They cover product pages, SEO and content, email,
  paid media and social. [octocrew.ai](https://octocrew.ai)
- **Follow the build.** The team writes about running marketing with AI agents on
  [Octocrew's LinkedIn](https://www.linkedin.com/company/octocrew).
- **Talk to the author.** Questions about the skills or about agents for your store go
  to Alina, [@uvallie](https://github.com/uvallie) on GitHub. Issues work too.

## Updates

New skills land here first. Watch the repo to hear about them, and follow
[@uvallie](https://github.com/uvallie) and [Octocrew on LinkedIn](https://www.linkedin.com/company/octocrew)
for the write-ups behind them.

## Contributing

Issues and pull requests are welcome. A skill gave bad advice? Open an issue with what you
asked and what it did. Before a pull request, read
[_system/CONVENTIONS.md](_system/CONVENTIONS.md) and run:

```bash
python3 scripts/validate_skills.py && python3 scripts/check_freshness.py && python3 -m unittest discover -s tests
```

## License

MIT. Use it for your store, your clients or your own product.
