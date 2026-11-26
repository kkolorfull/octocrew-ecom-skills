last-verified: 2026-11-26 · ttl-days: 90 · refresh: fetch support.google.com/a/answer/81126 and support.google.com/a/answer/14229414; fetch senders.yahooinc.com/best-practices and senders.yahooinc.com/faqs; search "Outlook high-volume sender requirements 550 5.7.515" and fetch support.microsoft.com "Fix NDR error 550 5.7.515"; fetch help.klaviyo.com/hc/en-us/articles/4417768780827 (DKIM selectors) and help.klaviyo.com/hc/en-us/articles/4416791883163 (Apple Mail Privacy Protection)

# Deliverability facts

Load this in Phase 2 of `email-flows`. Each fact carries its source and the date it was
checked. If a rule here conflicts with what a provider's page says today, the page wins;
update this file.

## Gmail (Google)

Sources: Google Workspace Admin Help, "Email sender guidelines" (support.google.com/a/answer/81126)
and "Email sender guidelines FAQ" (support.google.com/a/answer/14229414), both read
2026-11-26.

- **Who is a bulk sender:** a sender that sends close to 5,000 messages or more to
  personal Gmail accounts within 24 hours. Messages from the same primary domain count
  together. Once a sender meets this, it is permanently treated as a bulk sender.
- **Authentication for bulk senders:** SPF and DKIM set up, and a DMARC record. The
  DMARC policy may be `p=none`. The From domain must align with the SPF or the DKIM
  domain. DKIM key at least 1024 bits; 2048 recommended.
- **Unsubscribe:** marketing and subscribed messages must support one-click unsubscribe
  (List-Unsubscribe and List-Unsubscribe-Post headers) and show a visible unsubscribe
  link in the body. One-click is required only for marketing and promotional messages,
  not transactional ones. Google says to honor unsubscribes within 48 hours.
- **Spam rate:** keep the rate reported in Postmaster Tools below 0.30%. Google
  recommends staying below 0.10%.
- **Other requirements:** valid forward and reverse DNS (PTR) for sending IPs, TLS for
  transmission, messages formatted to RFC 5322. The ESP handles these for most stores.
- **Enforcement:** requirements applied from February 1, 2024. The FAQ says that from
  November 2025 Gmail is ramping up enforcement, and non-compliant messages will see
  disruptions including temporary and permanent rejections.

## Yahoo

Sources: Yahoo Sender Hub, best practices (senders.yahooinc.com/best-practices) and FAQ
(senders.yahooinc.com/faqs), as reported in search results read 2026-11-26.

- One-click unsubscribe via the List-Unsubscribe header (RFC 8058 method preferred) for
  marketing and subscribed mail; a link in the body alone doesn't satisfy it. Not
  required for transactional mail.
- Process unsubscribe requests within two days.
- Keep the spam complaint rate below 0.3%.
- Bulk senders publish a valid DMARC record (at least `p=none`) and pass DMARC.
- Whether the spam-rate rule covers all senders or only bulk senders reads differently
  across sources. Treat it as applying to everyone.

## Microsoft (Outlook.com, Hotmail, Live)

Sources: Microsoft Support, "Fix NDR error 550 5.7.515 in Outlook.com"
(support.microsoft.com), and Microsoft Tech Community post "Strengthening email
ecosystem: Outlook's new requirements for high-volume senders", read via search
2026-11-26.

- **High-volume sender:** 5,000 or more messages a day to Microsoft consumer addresses.
- **Requirements:** SPF passes, DKIM passes, DMARC at least `p=none` and aligned with
  SPF or DKIM (ideally both). The From domain must align with at least one of them.
- **Enforcement:** in effect since May 5, 2025. Non-compliant mail went first to Junk;
  unresolved cases are rejected with `550 5.7.515`.

## What this means for a small store

Most small stores send fewer than 5,000 messages a day to any one provider, so the
"bulk" rules don't technically bind them. Meet them anyway: they cost nothing once set
up, a single big send (Black Friday) can cross the threshold, and Gmail's bulk status
is permanent once reached.

## Klaviyo sending domain records

Source: Klaviyo Help Center, "Troubleshooting branded sending domain issues"
(help.klaviyo.com/hc/en-us/articles/4417768780827), read 2026-11-26.

- A branded sending domain uses a sending subdomain (Klaviyo's example: `send.<domain>`)
  plus a TXT verification record at the root (`klaviyo-site-verification=...`).
- **Static routing (CNAME records):** DKIM selectors by send type: marketing `km1`/`km2`,
  transactional `kt1`/`kt2`, service `ks1`/`ks2`; a second domain of the same type uses
  the next pair (`km3`/`km4`). Older setups may use legacy `kl`/`kl2` or `kl1`/`kl2`.
  Record names look like `km1._domainkey.<domain>`.
- **Dynamic routing (NS records):** the sending subdomain is delegated to Klaviyo's
  name servers (`ns1`-`ns4.klaviyo.com`, values vary by region), so DKIM lives under that
  subdomain and is managed by Klaviyo.
- The records the account generates are the authority. Selectors above are what the
  check script probes, not a guarantee.
- The DMARC record lives at `_dmarc.<root domain>` and is set at the DNS host, outside
  Klaviyo. Klaviyo offers to add `p=none` if none exists (Klaviyo Help, "Understanding
  DMARC", via search 2026-11-26).

## Apple Mail Privacy Protection (MPP)

Source: Klaviyo Help Center, "How to identify iOS 15 Mail Privacy Protection opens"
(help.klaviyo.com/hc/en-us/articles/4416791883163), read 2026-11-26.

- Introduced with iOS 15 and macOS Monterey in September 2021.
- With MPP on, the device preloads all images in incoming mail, including the tracking
  pixel, whether or not the person opens the email. These register as opens.
- Klaviyo marks Opened Email events with an **Apple Privacy Open** property (True or
  False), for opens on or after November 20, 2021.
- Klaviyo advises not treating automatic opens as evidence of engagement.
- What follows for this skill: judge flows and subject lines on clicks, placed orders and
  revenue per recipient; define "engaged" for sunset and segments by clicks, orders and
  non-privacy opens.
- MPP does not affect clicks or purchases (Mailchimp and Bloomreach help pages, via
  search 2026-11-26).

## Not verified, left out

Benchmarks for flow revenue, open or click rates by industry are not in this file. The
public ones are vendor reports with changing samples. If a user asks, search for the
ESP's current benchmark report, quote it with its date and sample, and say it's a
vendor's own data.
