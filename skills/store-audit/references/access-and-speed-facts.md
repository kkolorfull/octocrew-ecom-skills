last-verified: 2026-11-26 · ttl-days: 90 · refresh: read developers.openai.com/api/docs/bots, docs.perplexity.ai/docs/resources/perplexity-crawlers, the Anthropic help article "Does Anthropic crawl data from the web", developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers, developers.google.com/crawling/docs/robots-txt/robots-txt-spec, developers.google.com/speed/docs/insights/v5/get-started, web.dev/articles/vitals, developers.google.com/search/docs/appearance/core-web-vitals; keep CRAWLERS in scripts/page_check.py in step

# Access and speed facts

Load before telling an owner what a robots.txt line costs them, or before quoting a
speed threshold. Read from each vendor's own page on 2026-11-26.

## Which bots send shoppers, which only train

The question an owner actually has is "if I block this, do I disappear from somewhere
my customers look?" Sorted by that:

**Blocking these removes the store from an answer engine**

- *Googlebot* is Google Search. AI Overviews and AI Mode are built on the same index,
  so there is no separate "Google AI" bot to allow.
- *OAI-SearchBot* is how ChatGPT search finds sites. OpenAI: sites opted out "will not
  be shown in ChatGPT search answers", though they may still appear as a navigational
  link. Changes take about 24 hours.
- *PerplexityBot* surfaces and links sites in Perplexity's answers. Perplexity says it is
  not used to crawl content for training foundation models.
- *Claude-SearchBot* crawls to improve Claude's search results; Anthropic says blocking
  it may reduce the site's visibility and accuracy there.

**Blocking these is a training choice, not a visibility loss**

- *GPTBot*: OpenAI's training crawler. Disallowing it signals content should not be
  used to train its foundation models.
- *ClaudeBot*: Anthropic's training crawler.
- *Google-Extended*: not a crawler at all but a token in robots.txt (it has no user agent
  string of its own). It governs use for training Gemini models and for grounding in
  Gemini Apps and Vertex AI. Google: it "does not impact a site's inclusion in Google
  Search nor is it used as a ranking signal".

**User-initiated fetches** (a person asked the assistant to open the page)

- *ChatGPT-User*: OpenAI says robots.txt rules "may not apply" to these visits.
- *Perplexity-User*: Perplexity says it "generally ignores robots.txt rules".
- *Claude-User*: Anthropic lists it among bots that honor robots.txt; blocking it may
  reduce visibility in user-directed search.

Anthropic's bots also read the non-standard Crawl-delay line. Anthropic advises against
blocking its bots by IP, because the bot may then fail to read robots.txt at all.
Perplexity and Anthropic publish IP lists for verifying their bots.

Bingbot and CCBot are in the script's list, but their documentation was not read today;
report only whether they're allowed, not what that means.

## How Google applies robots.txt groups

From Google's robots.txt specification:

- A crawler obeys the group whose user agent matches it most specifically. Named groups
  and the `*` group "are not combined", so a bot given its own group ignores every `*`
  rule. Stores trip on this: adding `User-agent: GPTBot` / `Disallow: /private` to
  block one folder also releases GPTBot from the `*` rules.
- Among the rules in a group, the longest matching path wins; when an allow and a
  disallow of the same length both match, Google uses "the least restrictive rule".
- Only the first 500 KiB of the file are read.

`page_check.py` applies this logic. Other crawlers may resolve edge cases differently.

## Core Web Vitals

- Good means LCP within 2.5 s, INP under 200 ms and CLS under 0.1, measured at the 75th
  percentile of page loads, split by mobile and desktop (web.dev, updated 2024-10-31).
- Google Search Central "highly recommend[s]" good Core Web Vitals "for success with
  Search" and says they align with what its core ranking systems reward. It doesn't
  promise rankings for good scores. Treat speed as a buyer problem first.
- The pages read today gave no "poor" thresholds; don't quote any.

## PageSpeed Insights API

- Endpoint: `https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=<url>&strategy=mobile`,
  with `&key=` when a key exists. Google's own JavaScript sample calls it without a key.
- On 2026-11-26 a keyless call returned HTTP 429, "Quota exceeded ... Queries per day":
  the keyless quota is shared and was spent. Plan on a free key (Google Cloud console,
  PageSpeed Insights API enabled) or pagespeed.web.dev by hand.
- Google's get-started page: "We plan to discontinue including real-world data from the
  Chrome User Experience Report in this API." It points to the CrUX API and the CrUX
  History API. Until then the response carries field data in `loadingExperience` when
  the page has enough Chrome traffic. Lab data is one simulated load: good for finding
  causes, not a measure of what buyers felt.

## Sources (read 2026-11-26)

- https://developers.openai.com/api/docs/bots
- https://docs.perplexity.ai/docs/resources/perplexity-crawlers
- https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler
- https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers
- https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec
- https://web.dev/articles/vitals
- https://developers.google.com/search/docs/appearance/core-web-vitals
- https://developers.google.com/speed/docs/insights/v5/get-started
