#!/usr/bin/env python3
"""Apply the December 3, 2026 official-source corrections.

The official FAQ currently gives two different Pioneer’s Wake account-level
requirements. Preserve that conflict instead of selecting one number, and
refresh the Discord invite to the URL currently published by Community.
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


replace_once(
    "guides/gameplay.html",
    '"dateModified":"2026-12-02"',
    '"dateModified":"2026-12-03"',
)
replace_once(
    "guides/gameplay.html",
    'The official FAQ currently documents Tutorial, Open Range, Fortitude for Account Level 5+, and Pioneer’s Wake for Account Level 10+.',
    'The official FAQ currently documents Tutorial, Open Range and Fortitude at Account Level 5+. It gives conflicting Pioneer’s Wake requirements: one section says Level 5+, while the Game Lobby section says Level 10+, so check the current Lobby.',
)
replace_once(
    "guides/gameplay.html",
    'An expert mode for Account Level 10+ where Gold found returns to the earth upon death; extraction uses the Signal Fire.',
    'An expert mode with conflicting official requirements: the mode section says Account Level 5+, while the Game Lobby section says Level 10+. Gold returns to the earth upon death; extraction uses the Signal Fire.',
)
replace_once(
    "guides/gameplay.html",
    'pages reviewed December 2, 2026.',
    'pages reviewed December 3, 2026.',
)
replace_once(
    "guides/gameplay.html",
    'Checked December 2, 2026 against the official',
    'Checked December 3, 2026 against the official',
)

replace_once(
    "guides/launcher-troubleshooting.html",
    '"dateModified":"2026-12-02"',
    '"dateModified":"2026-12-03"',
)
replace_once(
    "guides/launcher-troubleshooting.html",
    'Evidence boundary · December 2, 2026:',
    'Evidence boundary · December 3, 2026:',
)
replace_once(
    "guides/launcher-troubleshooting.html",
    'https://discord.gg/SpQ62ksxS',
    'https://discord.com/invite/qA4gpWAA7Z',
)
replace_once(
    "guides/launcher-troubleshooting.html",
    'Checked December 2, 2026 against the official',
    'Checked December 3, 2026 against the official',
)

replace_once(
    "updates/index.html",
    '"dateModified":"2026-12-02"',
    '"dateModified":"2026-12-03"',
)
replace_once(
    "updates/index.html",
    'and explicitly lists Fortitude at Account Level 5+ and Pioneer’s Wake at Account Level 10+.',
    'and lists Fortitude at Account Level 5+. Its Pioneer’s Wake requirement currently conflicts: the mode description says Level 5+, while the Game Lobby section says Level 10+.',
)
replace_once(
    "updates/index.html",
    'FAQ checked December 2, 2026.',
    'FAQ checked December 3, 2026.',
)
replace_once(
    "updates/index.html",
    'https://discord.gg/SpQ62ksxS',
    'https://discord.com/invite/qA4gpWAA7Z',
)
replace_once(
    "updates/index.html",
    'Checked September 24, 2026 against the official Community page.',
    'Invite re-checked December 3, 2026 against the official Community page.',
)

for url in (
    "https://fatalfrontier1869.wiki/guides/gameplay.html",
    "https://fatalfrontier1869.wiki/guides/launcher-troubleshooting.html",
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
    text = text[:date_start] + "2026-12-03" + text[date_end:]
    path.write_text(text, encoding="utf-8")

print("Applied December 3 source corrections.")
