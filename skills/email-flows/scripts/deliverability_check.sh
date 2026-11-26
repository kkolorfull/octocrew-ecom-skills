#!/usr/bin/env bash
# Deliverability preflight for a store's sending domain.
#
# Reads public DNS only (dig): SPF, DMARC, DKIM at common selectors, MX, and whether a
# Klaviyo sending subdomain is set up. Prints findings as OK / FIX / CHECK lines.
# It can't see reputation, complaints or bounces, and it can't prove alignment: that
# needs the headers of one real email.
#
# Usage: deliverability_check.sh <domain> [--subdomain send] [--selectors "s1 s2"]
# Exit: 0 when the check ran (findings or not), 2 on bad usage or no dig.
# Works with the bash 3.2 that ships with macOS.

set -u

SUBDOMAIN="send"
EXTRA_SELECTORS=""
DOMAIN=""

while [ $# -gt 0 ]; do
  case "$1" in
    --subdomain|--selectors)
      if [ $# -lt 2 ]; then echo "$1 needs a value" >&2; exit 2; fi
      if [ "$1" = "--subdomain" ]; then SUBDOMAIN="$2"; else EXTRA_SELECTORS="$2"; fi
      shift 2 ;;
    -h|--help) sed -n '2,12p' "$0"; exit 0 ;;
    *) DOMAIN="$1"; shift ;;
  esac
done

if [ -z "$DOMAIN" ]; then
  echo "Usage: $0 <domain> [--subdomain send] [--selectors \"s1 s2\"]" >&2
  exit 2
fi
if ! command -v dig >/dev/null 2>&1; then
  echo "dig is not installed. On macOS it ships with the system; on Debian/Ubuntu: apt install dnsutils." >&2
  exit 2
fi

# Normalize: strip scheme, path, port, a leading www. and an email's local part.
DOMAIN=$(printf '%s' "$DOMAIN" | tr 'A-Z' 'a-z' | sed -e 's#^[a-z]*://##' -e 's#/.*$##' -e 's#:.*$##' -e 's#^.*@##' -e 's#^www\.##')

# Organizational domain, roughly: last two labels, or three for two-letter
# second-level suffixes like co.uk or com.au. Good enough for a DMARC fallback.
org_domain() {
  echo "$1" | awk -F. '{
    n = NF
    if (n >= 3 && length($n) == 2 && length($(n-1)) <= 3) print $(n-2) "." $(n-1) "." $n
    else if (n >= 2) print $(n-1) "." $n
    else print $0
  }'
}
ROOT=$(org_domain "$DOMAIN")

q() { dig +short +time=3 +tries=1 "$2" "$1" 2>/dev/null; }
# TXT records come back quoted and sometimes split into several strings; join them.
txt() { q "$1" TXT | sed -e 's/" "//g' -e 's/^"//' -e 's/"$//'; }

FIXES=0
CHECKS=0
ok()    { echo "  OK     $*"; }
fix()   { echo "  FIX    $*"; FIXES=$((FIXES + 1)); }
check() { echo "  CHECK  $*"; CHECKS=$((CHECKS + 1)); }
tag()   { echo "$1" | tr ';' '\n' | sed 's/^ *//' | grep -i "^$2=" | head -1 | cut -d= -f2- | tr -d ' '; }

echo "Deliverability preflight: $DOMAIN  (organizational domain: $ROOT)"
echo "Date: $(date +%Y-%m-%d). Public DNS only."
echo

# --- MX -------------------------------------------------------------------
echo "MX (where replies to the From address go)"
MX=$(q "$DOMAIN" MX)
if [ "$(echo "$MX" | awk '{print $2}' | head -1)" = "." ]; then
  check "Null MX on $DOMAIN: the domain says it accepts no mail. Don't use it as a From address."
elif [ -n "$MX" ]; then
  ok "MX found: $(echo "$MX" | awk '{print $2}' | tr '\n' ' ')"
else
  check "No MX on $DOMAIN. Replies to the From address may bounce. Fine only if replies go elsewhere."
fi
echo

# --- SPF ------------------------------------------------------------------
spf_report() {
  local host="$1" label="$2" records count rec lookups
  records=$(txt "$host" | grep -i '^v=spf1')
  count=$(printf '%s' "$records" | grep -c -i 'v=spf1')
  if [ "$count" -eq 0 ]; then
    if [ "$label" = "root" ]; then
      fix "No SPF record on $host. Add one TXT record starting v=spf1 that lists every service sending as this domain."
    else
      echo "  -      No SPF TXT on $host (normal if the subdomain is delegated or a CNAME)."
    fi
    return
  fi
  if [ "$count" -gt 1 ]; then
    fix "$count SPF records on $host. Receivers treat this as an error. Merge them into one."
  fi
  rec=$(printf '%s\n' "$records" | head -1)
  echo "         $host: $rec"
  case "$rec" in
    *"+all"*) fix "SPF ends in +all on $host: anyone may send as this domain. Use ~all or -all." ;;
    *"?all"*) check "SPF ends in ?all on $host (neutral). ~all or -all is the usual setting." ;;
    *"-all"*|*"~all"*) ok "SPF on $host ends in a restrictive 'all'." ;;
    *"redirect="*) ok "SPF on $host hands off to another record with redirect=." ;;
    *) check "SPF on $host has no 'all' term." ;;
  esac
  lookups=$(echo "$rec" | tr ' ' '\n' | grep -c -i -E '^(\+|-|~|\?)?(include:|a$|a:|mx$|mx:|ptr|exists:|redirect=)')
  if [ "$lookups" -gt 10 ]; then
    fix "SPF on $host has $lookups lookup terms at the top level alone; the limit is 10 including nested ones."
  elif [ "$lookups" -ge 8 ]; then
    check "SPF on $host has $lookups lookup terms before counting nested includes; close to the limit of 10."
  fi
}

echo "SPF"
spf_report "$DOMAIN" root
spf_report "$SUBDOMAIN.$DOMAIN" sub
echo

# --- DMARC ----------------------------------------------------------------
echo "DMARC"
DMARC=$(txt "_dmarc.$DOMAIN" | grep -i '^v=DMARC1')
DMARC_AT="_dmarc.$DOMAIN"
if [ -z "$DMARC" ] && [ "$ROOT" != "$DOMAIN" ]; then
  DMARC=$(txt "_dmarc.$ROOT" | grep -i '^v=DMARC1')
  DMARC_AT="_dmarc.$ROOT (inherited)"
fi
if [ -z "$DMARC" ]; then
  fix "No DMARC record. Gmail, Yahoo and Microsoft expect one from bulk senders. Start with: v=DMARC1; p=none; rua=mailto:<a mailbox you read>"
  P=""; ADKIM=""; ASPF=""
else
  echo "         $DMARC_AT: $(echo "$DMARC" | head -1)"
  P=$(tag "$DMARC" p); SP=$(tag "$DMARC" sp); RUA=$(tag "$DMARC" rua)
  ADKIM=$(tag "$DMARC" adkim); ASPF=$(tag "$DMARC" aspf); PCT=$(tag "$DMARC" pct)
  case "$P" in
    reject|quarantine) ok "DMARC policy p=$P (enforced)." ;;
    none) ok "DMARC policy p=none: meets the bulk sender minimum. Move to quarantine once reports show all your senders pass." ;;
    *) fix "DMARC record has no valid p= tag." ;;
  esac
  [ -n "$SP" ] && echo "         Subdomain policy sp=$SP"
  [ -n "$PCT" ] && [ "$PCT" != "100" ] && check "pct=$PCT: the policy applies to only part of the mail."
  if [ -z "$RUA" ]; then
    check "No rua= address: you get no aggregate reports, so you can't see who sends as your domain."
  else
    ok "Aggregate reports go to $RUA"
  fi
fi
echo

# --- DKIM -----------------------------------------------------------------
echo "DKIM (probing common selectors; a miss here is not proof DKIM is missing)"
SELECTORS="km1 km2 km3 km4 kt1 kt2 ks1 ks2 kl kl1 kl2 google selector1 selector2 k1 k2 k3 s1 s2 smtpapi default dkim mail mandrill mxvault $EXTRA_SELECTORS"
FOUND=""
EMPTY=0
# Some domains publish a wildcard key record; then every selector "exists" and the probe
# tells us nothing. Test a selector nobody uses first.
LEVELS=""
for base in "$DOMAIN" "$SUBDOMAIN.$DOMAIN"; do
  probe="octocrew-probe-$$._domainkey.$base"
  if [ -n "$(q "$probe" TXT)$(q "$probe" CNAME)" ]; then
    check "$base answers for any DKIM selector (wildcard record), so selector probing can't tell anything there. Read a real email's headers instead."
  else
    LEVELS="$LEVELS $base"
  fi
done
for sel in $SELECTORS; do
  for base in $LEVELS; do
    host="$sel._domainkey.$base"
    cname=$(q "$host" CNAME)
    rec=$(txt "$host" | grep -i -E 'v=DKIM1|k=rsa|p=' | head -1)
    if [ -n "$cname" ] || [ -n "$rec" ]; then
      FOUND="$FOUND $sel"
      if [ -n "$cname" ]; then
        echo "         $host -> CNAME $cname"
      else
        echo "         $host -> key published"
      fi
      case "$rec" in *"p=;"*|*"p=") EMPTY=$((EMPTY + 1)); check "$host has an empty key (revoked)." ;; esac
    fi
  done
done
if [ -n "$FOUND" ]; then
  ok "DKIM keys found at selector(s):$FOUND"
else
  check "No DKIM key at the probed selectors. Ask for one real marketing email's headers and read dkim=pass header.d=... and header.s=<selector>. Then rerun with --selectors <selector>."
fi
echo

# --- Klaviyo sending subdomain ---------------------------------------------
echo "Klaviyo branded sending domain ($SUBDOMAIN.$DOMAIN)"
NS=$(q "$SUBDOMAIN.$DOMAIN" NS)
SUBCNAME=$(q "$SUBDOMAIN.$DOMAIN" CNAME)
VERIFY=$(txt "$ROOT" | grep -i 'klaviyo-site-verification' | head -1)
if echo "$NS" | grep -qi klaviyo; then
  ok "$SUBDOMAIN.$DOMAIN is delegated to Klaviyo name servers (dynamic routing). DKIM and SPF for it are managed there."
elif echo "$SUBCNAME" | grep -qi klaviyo; then
  ok "$SUBDOMAIN.$DOMAIN is a CNAME to Klaviyo (static routing)."
elif [ -n "$NS$SUBCNAME" ]; then
  echo "  -      $SUBDOMAIN.$DOMAIN exists but doesn't point to Klaviyo (another platform, or another subdomain name)."
else
  echo "  -      No $SUBDOMAIN.$DOMAIN found. If the store uses Klaviyo, check Settings > Domains for the branded sending domain."
fi
if [ -n "$VERIFY" ]; then
  ok "Klaviyo site verification TXT present on $ROOT."
fi
echo

# --- Alignment ------------------------------------------------------------
echo "Alignment (what DNS can and can't show)"
echo "  DMARC passes when the From domain matches the domain that DKIM signs (d=) or the"
echo "  domain SPF checked (the return-path), at the organizational level unless strict."
echo "  adkim=${ADKIM:-r (default, relaxed)}  aspf=${ASPF:-r (default, relaxed)}"
[ "${ADKIM:-r}" = "s" ] && check "adkim=s: DKIM must sign with exactly the From domain; a send.<domain> signature won't align."
[ "${ASPF:-r}" = "s" ] && check "aspf=s: the return-path must equal the From domain exactly; most ESPs use a subdomain."
echo "  To confirm: open one real email in Gmail > Show original. Look for"
echo "  spf=pass, dkim=pass header.d=<your domain>, dmarc=pass."
echo

echo "Summary: $FIXES to fix, $CHECKS to check by hand."
echo "Not covered by DNS: spam complaint rate (Google Postmaster Tools), one-click unsubscribe"
echo "headers, bounce rate, list hygiene. Check those in the email platform."
exit 0
