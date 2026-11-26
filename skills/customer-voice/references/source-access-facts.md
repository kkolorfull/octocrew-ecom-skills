last-verified: 2026-11-26 · ttl-days: 90 · refresh: fetch https://www.amazon.com/product-reviews/<any ASIN>/ logged out and note any redirect; fetch https://www.reddit.com/r/<sub>/search.json?q=test logged out; fetch one https://www.trustpilot.com/review/<domain> page; read developers.google.com/youtube/v3/determine_quota_cost; search "<app> export reviews csv" on judge.me/help, support.okendo.io, support.yotpo.com, help.loox.io

# Source access facts

What each source allowed without a login on the date above. Access rules change often;
when today is past the TTL, re-run the refresh checks before relying on them, and say so
in one line. If a source now needs a login, skip it and say so. Never sign in.

## Review app exports (the store's own reviews)

All four apps named in TOOLS.md export reviews as a CSV from their admin. Each line
below was read on the app's own help page on 2026-11-26.

- **Judge.me:** Reviews, then Export (top right); "Export all reviews" gives one file
  with published, hidden, pending and archived reviews and a status column. The CSV holds
  title, body, rating, date and source, and also customer name, email and IP address.
  One file holds at most 100,000 reviews.
  Source: https://judge.me/help/en/articles/8236266-exporting-reviews
- **Okendo:** Settings, Import/Export, the export icon next to Reviews; pick a date
  range and review sources, then Request Export. A download link arrives by email.
  Source: https://support.okendo.io/en/articles/10584118-managing-data-exports
- **Yotpo:** Manage, Reviews; filter if needed; Export (top right). The CSV link arrives
  by email, which the page says can take up to an hour.
  Source: https://support.yotpo.com/docs/exporting-reviews-from-yotpo
- **Loox:** Manage Reviews, the "..." menu, "Export all reviews" (product reviews and
  store reviews have separate tabs), or "Export filtered reviews".
  Source: https://help.loox.io/article/21-how-do-i-export-my-reviews

Menu labels move between app versions. If a path doesn't match, search the app's help
centre for "export reviews".

Exports can hold customer names, emails and IP addresses. `review_sample.py` prints only
rating, date, product, title and text; don't copy personal fields into any brand file.

## Amazon

Tested on 2026-11-26, logged out:

- A full review page (`amazon.com/product-reviews/<ASIN>/`) redirected to the Amazon
  sign-in page. Treat it as a login wall and skip it.
- Product pages did not return readable content to automated fetches (one tool got a
  503, a scripted request got a page with no reviews in it).

So the free path is the user: ask them to paste 20-30 reviews they copied from the
category's top products while browsing as usual, and mark those quotes "pasted by user"
with the product URL. If the agent has its own browser and a product page shows reviews
without sign-in, those visible reviews are fair to read.

## Reddit

Tested on 2026-11-26, logged out:

- Requests to Reddit's `.json` endpoints returned 403. Secondary sources report Reddit
  shut off unauthenticated JSON access in 2026; not confirmed on a Reddit page.
- A thread page (an r/pourover thread with 87 comments) was readable in full, post and
  comments, through a page-reading fetch tool. Another fetch tool refused reddit.com
  outright. If yours refuses, try the thread URL in a different reader, or ask the user
  to paste the thread.
- Find threads with a web search ("reddit <category> worth it"); search results include
  mirror sites, so open the reddit.com URL itself.

## Trustpilot

- Company review pages (`trustpilot.com/review/<domain>`) showed full review text, names
  and dates to a page-reading fetch on 2026-11-26. A plain scripted request got 403, so
  use the agent's page-reading tool rather than a script.

## YouTube comments

- The YouTube Data API `commentThreads.list` method costs 1 quota unit per call, and a
  project gets 10,000 units a day by default. It needs a free API key
  (`YOUTUBE_API_KEY`).
  Source: https://developers.google.com/youtube/v3/determine_quota_cost (read 2026-11-26)
- Without a key, read what a page fetch returns. If no comments come back, use the
  video description and the reviewer's own points, and say comments were not read.
