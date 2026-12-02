#!/usr/bin/env python3
"""Apply the December 2, 2026 official-source refresh.

The source pages are intentionally static and several are minified onto long
lines. Exact replacements keep this update reviewable and fail loudly if the
expected previous copy is no longer present.
"""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def replace_once(relative_path: str, old: str, new: str) -> None:
    path = ROOT / relative_path
    text = path.read_text(encoding="utf-8")
    if text.count(new) == 1:
        return
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{relative_path}: expected one match, found {count}: {old[:80]!r}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def replace_all(relative_path: str, old: str, new: str, expected: int) -> None:
    path = ROOT / relative_path
    text = path.read_text(encoding="utf-8")
    count = text.count(old)
    if count != expected:
        raise RuntimeError(f"{relative_path}: expected {expected} matches, found {count}: {old[:80]!r}")
    path.write_text(text.replace(old, new), encoding="utf-8")


# Cost and current starter offer.
replace_once(
    "guides/is-fatal-frontier-1869-free.html",
    '"dateModified":"2026-08-26"',
    '"dateModified":"2026-12-02"',
)
replace_once(
    "guides/is-fatal-frontier-1869-free.html",
    'The FAQ currently promotes a new-player package described as “$65 free,” consisting of a 72-hour Pass, 80 Claims and 1,500 Greenbacks.',
    'As checked December 2, the FAQ promotes a new-player package described as “$45 free,” consisting of a 7-day Pass, 80 Claims and 500 Greenbacks.',
)
replace_once(
    "guides/is-fatal-frontier-1869-free.html",
    '<h3>Is the advertised $65 starter offer real cash?</h3><p>The FAQ describes it as a package containing a 72-hour Pass, Claims and Greenbacks. It should not be described as $65 in withdrawable cash.</p>',
    '<h3>Is the advertised $45 starter offer real cash?</h3><p>No. The current FAQ describes a promotional bundle containing a 7-day Pass, 80 Claims and 500 Greenbacks. It should not be described as $45 in withdrawable cash.</p>',
)
replace_once(
    "guides/is-fatal-frontier-1869-free.html",
    'Checked August 26, 2026 against the official',
    'Checked December 2, 2026 against the official',
)
replace_once(
    "guides/is-fatal-frontier-1869-free.html",
    'Terms of Service</a> effective April 11, 2026.',
    'Terms of Service</a> effective November 27, 2026.',
)
replace_once(
    "guides/is-fatal-frontier-1869-free.html",
    '<span>Checked Aug 2026</span>',
    '<span>Checked Dec 2026</span>',
)

# Greenbacks and the current promotional allocation.
replace_once(
    "systems/greenbacks.html",
    '"dateModified":"2026-10-14"',
    '"dateModified":"2026-12-02"',
)
replace_once(
    "systems/greenbacks.html",
    'The FAQ currently advertises 1,500 Greenbacks as part of a broader new-player package.',
    'As checked December 2, the FAQ advertises 500 Greenbacks as part of a broader $45 new-player package with a 7-day Pass and 80 Claims.',
)
replace_once(
    "systems/greenbacks.html",
    'Checked August 27, 2026 against the official',
    'Checked December 2, 2026 against the official',
)
replace_once(
    "systems/greenbacks.html",
    '<span>Checked Aug 2026</span>',
    '<span>Checked Dec 2026</span>',
)

# Conservative money strategy and current offer.
replace_once(
    "money/how-to-make-money.html",
    '"dateModified":"2026-09-15"',
    '"dateModified":"2026-12-02"',
)
replace_once(
    "money/how-to-make-money.html",
    'The official FAQ currently advertises a new-player package containing a 72-hour Pass, 80 Claims and 1,500 Greenbacks. It is a developer promotion that can change, not $65 in withdrawable cash.',
    'As checked December 2, the official FAQ advertises a new-player package containing a 7-day Pass, 80 Claims and 500 Greenbacks. It is a developer promotion that can change, not $45 in withdrawable cash.',
)
replace_once(
    "money/how-to-make-money.html",
    'Checked August 27, 2026 against the official',
    'Checked December 2, 2026 against the official',
)
replace_once(
    "money/how-to-make-money.html",
    'Terms of Service</a> effective April 11, 2026.',
    'Terms of Service</a> effective November 27, 2026.',
)
replace_once(
    "money/how-to-make-money.html",
    '<span>Checked Aug 2026</span>',
    '<span>Checked Dec 2026</span>',
)

# Withdrawal rules and the new dormant-account warning.
replace_once(
    "money/payout-methods.html",
    '"dateModified":"2026-09-17"',
    '"dateModified":"2026-12-02"',
)
replace_once(
    "money/payout-methods.html",
    'under the Terms effective April 11, 2026,',
    'under the Terms effective November 27, 2026,',
)
replace_once(
    "money/payout-methods.html",
    '</tbody></table>\n\n\n<h2 id="diagnose">',
    '</tbody></table>\n\n<h2 id="account-status">Can inactivity affect a stored balance?</h2><p>Yes. The Terms effective November 27, 2026 say an Account may be treated as dormant after 90 continuous days without a login. Paydirt reserves the right to close a dormant Account, and account closure forfeits virtual currency and virtual resources. The Terms also require the latest supported game client and allow outdated-client use to trigger restrictions or investigation.</p><div class="withdrawal-warning"><strong>Practical rule:</strong> do not treat the Game Account as a bank or long-term cash-storage service. Keep the client current, review the live dashboard, preserve withdrawal records and contact official Support before a long absence if a material balance is involved.</div>\n\n<h2 id="diagnose">',
)
replace_once(
    "money/payout-methods.html",
    'Evidence boundary · September 15, 2026:',
    'Evidence boundary · December 2, 2026:',
)
replace_once(
    "money/payout-methods.html",
    'Checked September 15, 2026 against the official',
    'Checked December 2, 2026 against the official',
)
replace_once(
    "money/payout-methods.html",
    'Terms of Service</a> effective April 11, 2026',
    'Terms of Service</a> effective November 27, 2026',
)
replace_once(
    "money/payout-methods.html",
    '<a href="#limits">Limits &amp; taxes</a>',
    '<a href="#limits">Limits &amp; taxes</a><a href="#account-status">Dormant accounts</a>',
)
replace_once(
    "money/payout-methods.html",
    '<a href="#account-status">Dormant accounts</a><a href="#account-status">Dormant accounts</a>',
    '<a href="#account-status">Dormant accounts</a>',
)
replace_once(
    "money/payout-methods.html",
    '<span>Checked Sep 2026</span>',
    '<span>Checked Dec 2026</span>',
)

# Current mode list from the official FAQ.
replace_once(
    "guides/gameplay.html",
    '"dateModified":"2026-08-27"',
    '"dateModified":"2026-12-02"',
)
replace_once(
    "guides/gameplay.html",
    'The official FAQ currently explains a short Tutorial and the main Open Range mode. It references Story Mode as taking place one year earlier but does not clearly publish its current availability.',
    'The official FAQ currently documents Tutorial, Open Range, Fortitude for Account Level 5+, and Pioneer’s Wake for Account Level 10+.',
)
replace_once(
    "guides/gameplay.html",
    '<tr><td>Story Mode</td><td>Referenced as events taking place one year before Open Range, but current public details do not clearly confirm availability or structure.</td><td>Wait for a current in-launcher or developer description.</td></tr>',
    '<tr><td>Fortitude</td><td>A frozen northern island for Account Level 5+, with Signal Fire extraction only.</td><td>Veteran survival runs after learning Open Range.</td></tr><tr><td>Pioneer’s Wake</td><td>An expert mode for Account Level 10+ where Gold found returns to the earth upon death; extraction uses the Signal Fire.</td><td>High-risk runs only after the core loop is reliable.</td></tr>',
)
replace_once(
    "guides/gameplay.html",
    'pages reviewed August 27, 2026.',
    'pages reviewed December 2, 2026.',
)
replace_once(
    "guides/gameplay.html",
    'Checked August 27, 2026 against the official',
    'Checked December 2, 2026 against the official',
)
replace_once(
    "guides/gameplay.html",
    '<span>Checked Aug 2026</span>',
    '<span>Checked Dec 2026</span>',
)

# Latest-client warning in the existing launcher troubleshooting page.
replace_once(
    "guides/launcher-troubleshooting.html",
    '"dateModified":"2026-09-24"',
    '"dateModified":"2026-12-02"',
)
replace_once(
    "guides/launcher-troubleshooting.html",
    '<h2 id="sequence">Use this six-step diagnostic sequence</h2>',
    '<div class="callout"><h3>Use the current client</h3><p>The Terms effective November 27, 2026 require the latest supported Game Client Application. If the launcher offers an update, let it finish before retrying; continued use of an outdated client can lead to restricted gameplay or account investigation under the current Terms.</p></div><h2 id="sequence">Use this six-step diagnostic sequence</h2>',
)
replace_once(
    "guides/launcher-troubleshooting.html",
    'Evidence boundary · September 15, 2026:',
    'Evidence boundary · December 2, 2026:',
)
replace_once(
    "guides/launcher-troubleshooting.html",
    'Checked September 24, 2026 against the official',
    'Checked December 2, 2026 against the official',
)
replace_once(
    "guides/launcher-troubleshooting.html",
    'Community page</a> and <a href="https://www.fatalfrontier.com/community/dev-update-john-bannon-comes-looking-for-you"',
    'Community page</a>, <a href="https://www.fatalfrontier.com/terms-of-service" rel="nofollow noopener">Terms effective November 27, 2026</a> and <a href="https://www.fatalfrontier.com/community/dev-update-john-bannon-comes-looking-for-you"',
)

# Legit review: update the legal evidence without turning it into promotion.
replace_once(
    "reviews/is-fatal-frontier-1869-legit.html",
    '"dateModified":"2026-09-26"',
    '"dateModified":"2026-12-02"',
)
replace_once(
    "reviews/is-fatal-frontier-1869-legit.html",
    'The Terms also say transactions may take five or more business days and paid purchases are generally non-refundable.',
    'The Terms also say transactions may take five or more business days, paid purchases are generally non-refundable, and an Account may be treated as dormant after 90 continuous days without a login.',
)
replace_once(
    "reviews/is-fatal-frontier-1869-legit.html",
    'Checked September 8, 2026 against the official',
    'Checked December 2, 2026 against the official',
)

# Update log gets the terms refresh and current official FAQ changes.
replace_once(
    "updates/index.html",
    '"dateModified":"2026-10-14"',
    '"dateModified":"2026-12-02"',
)
replace_once(
    "updates/index.html",
    '<section class="section"><div class="container"><h2>October 7: Fortitude and patch 1.43.1</h2>',
    '<section class="section"><div class="container"><h2>November 27: Terms and account-status rules updated</h2><p>The newly effective Terms keep the U.S. PayPal destination, $5 minimum and possible five-or-more-business-day processing window already covered in this Wiki. They also state that an Account may be treated as dormant after 90 continuous days without a login, and that Paydirt may close a dormant Account. Account closure forfeits virtual currency and virtual resources under the published terms.</p><p>The same Terms require the latest supported client. Separately, the current FAQ now advertises a $45 starter package with a 7-day Pass, 80 Claims and 500 Greenbacks, and explicitly lists Fortitude at Account Level 5+ and Pioneer’s Wake at Account Level 10+.</p><p class="source-note">Terms effective November 27; FAQ checked December 2, 2026. Read the <a href="https://www.fatalfrontier.com/terms-of-service" rel="nofollow noopener">official Terms</a>, <a href="https://www.fatalfrontier.com/faqs" rel="nofollow noopener">official FAQ</a>, <a href="/money/payout-methods.html#account-status">dormant-account explanation</a> and <a href="/guides/is-fatal-frontier-1869-free.html#price">current offer context</a>.</p><h2>October 7: Fortitude and patch 1.43.1</h2>',
)
replace_once(
    "updates/index.html",
    '<div class="log-list">',
    '<div class="log-list"><a class="log-row" href="https://www.fatalfrontier.com/terms-of-service" rel="nofollow noopener"><span class="log-date">27 Nov 2026</span><span class="log-title">Terms update adds dormant-account and latest-client rules.</span><span class="log-arrow">↗</span></a>',
)
replace_once(
    "updates/index.html",
    '<span>Last checked Sep 2026</span>',
    '<span>Last checked Dec 2026</span>',
)

# Sitemap lastmod for every materially refreshed indexable page.
for url in (
    "https://fatalfrontier1869.wiki/guides/gameplay.html",
    "https://fatalfrontier1869.wiki/guides/is-fatal-frontier-1869-free.html",
    "https://fatalfrontier1869.wiki/guides/launcher-troubleshooting.html",
    "https://fatalfrontier1869.wiki/money/how-to-make-money.html",
    "https://fatalfrontier1869.wiki/money/payout-methods.html",
    "https://fatalfrontier1869.wiki/reviews/is-fatal-frontier-1869-legit.html",
    "https://fatalfrontier1869.wiki/systems/greenbacks.html",
    "https://fatalfrontier1869.wiki/updates/",
):
    path = ROOT / "sitemap.xml"
    text = path.read_text(encoding="utf-8")
    marker = f"<loc>{url}</loc><lastmod>"
    start = text.find(marker)
    if start < 0:
        raise RuntimeError(f"sitemap.xml: missing URL {url}")
    date_start = start + len(marker)
    date_end = text.find("</lastmod>", date_start)
    text = text[:date_start] + "2026-12-02" + text[date_end:]
    path.write_text(text, encoding="utf-8")

print("Applied December 2 official-source refresh.")
