last-verified: 2026-11-26 · ttl-days: 90 · refresh: open https://www.facebook.com/ads/library/ logged out and read the intro text under "Ad Library"; run one exact-phrase brand search (country set, active ads, all ad types) and check each card shows Library ID, "Started running on", platforms, and "multiple versions" or "ads use this creative"

# Meta Ad Library facts

What the library shows, as read on the date above. When today is past the TTL, re-check
before relying on it and say so in one line.

## What is in it

Meta's own text on the library's landing page (read 2026-11-26) says it covers:

- all ads currently running across Meta technologies;
- ads about social issues, elections or politics from the past seven years;
- ads that ran anywhere in the EU in the past year;
- ads that ran in the UK in the past year and after July 1, 2025.

It also says an ad appears within 24 hours of its first impression, and changes to an ad
show within 24 hours.
Source: https://www.facebook.com/ads/library/ (read 2026-11-26)

What it means for this skill:

- **Outside the EU and UK, a commercial ad leaves the library when it stops running**
  (read from Meta's wording above, not tested separately). You can't look back at a US competitor's stopped ads. That is why the rerun
  keeps its own record of Library IDs in `competitors.md`: the history is yours to keep.
- **For EU and UK searches, stopped ads stay visible for a year,** so a first run there
  can see recent history. Use the active filter to keep runs comparable.

## What each ad card shows

Seen on result cards on 2026-11-26 (US, active ads, keyword and exact-phrase searches):

- a **Library ID** (a long number; use it as the key in the diff);
- **"Started running on <date>"**;
- the **platforms** it runs on (icons);
- **"This ad has multiple versions"** when the advertiser runs several variations under
  one entry, or **"<n> ads use this creative and text"** when the same ad runs several
  times;
- the advertiser name, the creative and its text, the landing-page link and button,
  and a "See ad details" link.

The result cards seen showed no spend or reach figures. Don't estimate spend from the
library.

## How to search a competitor

Tested on 2026-11-26: an exact-phrase search on a brand name returned that brand's own
ads plus creator partnership ads that mention it. The URL pattern:

```
https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=<US>&q=%22<Brand%20Name>%22&search_type=keyword_exact_phrase&media_type=all
```

Keep the cards whose advertiser is the competitor. Searching by the advertiser's page
(page ID) also exists in the library, but that route was not tested for this file.

## Access

- The library page and search results loaded for a logged-out, page-rendering fetch on
  2026-11-26. It is a public transparency tool, unlike brand pages on Facebook and
  Instagram, which need a login and are skipped.
- A plain scripted request may get an empty shell, since the results load with
  JavaScript. If results don't render, ask the user to run the same search and paste the
  ad text with the start dates, or share screenshots.

## Search settings to record

Record these in `competitors.md` and reuse them on every rerun, or the diff will show
changes that are only filter changes:

- country (the store's main market);
- ad category: all ads;
- active status: active ads;
- the exact search phrase used for each competitor.
