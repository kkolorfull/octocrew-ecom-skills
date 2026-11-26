# Brand memory

Skills share what they learn about a store through one folder. Each skill reads what it
needs and writes only the files it owns. That way the voice the brand skill found is the
voice the email skill writes in, and the objections the customer skill found are the
ones the product pages answer.

## Where it lives

- One store: `./brand/`
- Several stores (agencies, or one person with two brands): `./brands/<slug>/`, with the
  active slug written in `./brands/active` (one line). `/start-here` sets this up when
  you say "new store" or "new client".

`start-here/scripts/brand_context.py --dir` prints the active folder.

Working files sit in hidden folders next to the brand files. Skills read them, but they
aren't part of the profile:

| Folder | What it holds |
|---|---|
| `.snapshot/` | The latest catalog snapshot, from `/start-here` |
| `.research/` | Evidence packs from `/customer-voice` |
| `.competitors/<slug>/<date>/` | Competitor snapshots that `/competitor-watch` compares on a rerun |
| `.history/` | Old versions of overwritten files |

## The files

| File | Owner | What it holds |
|---|---|---|
| `brand.yaml` | start-here | Store name, URL, platform, markets, currency, and when each file was last updated |
| `store-facts.md` | start-here; any skill may add a verified fact | The fact sheet: shipping, returns, guarantees, certifications, origin, awards and review counts. One fact per line, with its source. The claim gate reads it |
| `catalog.md` | start-here, product-pages | Collections, hero products, price range, bestsellers if known, margins if the owner shares them |
| `voice.md` | brand-voice | Voice summary, do/don't word lists, sample lines, how the voice shifts by channel |
| `customers.md` | customer-voice | Segments and verbatim customer language: pains, wants, objections and the words they use, each with a source URL |
| `competitors.md` | competitor-watch | 3-6 competitors: price points, offers, shipping and returns, ad hooks, review complaints, the date checked |
| `learnings.md` | weekly-store-report; explicit user feedback | Append-only. One line per lesson, with sample size and source |
| `assets.md` | every skill | Append-only. One line per thing made: date, skill, path, what it is for |

## Rules

- **Before overwriting** a file, copy the old one to `.history/<file>.<YYYY-MM-DD>.md`.
  Then write, and show a three-line summary of what changed.
- **Quote customers, don't paraphrase them.** `customers.md` keeps their words exactly.
- **Learnings come from data.** Each entry carries `n=` and `source:`, for example:
  `- [2026-11-20] [email-flows] cart email 1 at 1h beat 4h on placed orders (n=2 weeks, ~900 sessions each; source: Klaviyo export)`.
  A hunch is a remark in a report, not a learning.
- **Other skills propose, they don't write.** A skill that spots a likely lesson puts it
  under "Proposed learnings" in its report. `/weekly-store-report` or the user moves it
  into `learnings.md` once the data backs it.
- **History of repeated checks** lives under `./campaigns/<skill>/` (for example the
  frozen query set and run logs in `./campaigns/ai-visibility/`).
- **Generators read learnings** and say in one line when one changed the work.
- **Nothing here goes into the assistant's own memory.** The brand folder is the record.
