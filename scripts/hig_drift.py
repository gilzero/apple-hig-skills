# @file: hig_drift.py
# @desc: find HIG pages changed upstream
"""Compare Apple's live change logs with the state recorded in hig.lock.json.

Usage: python3 scripts/hig_drift.py            # list pages that changed, and the sections that cite them
       python3 scripts/hig_drift.py --update   # record today's state, after the references are brought up to date

Exit 1 when something changed upstream. Reads every HIG page once, a few at a
time. Standard library only, Python 3.9 or later.
"""

from __future__ import annotations

import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LOCK = REPO / "hig.lock.json"
sys.path.insert(0, str(REPO / "skills" / "apple-hig-native" / "scripts"))

import hig_page

CHANGE_ROW = re.compile(r"^\| ([A-Z][a-z]+ \d{1,2}, \d{4}) \| (.*) \|$", re.MULTILINE)
HEADING = re.compile(r"^## (.+?) \(HIG: ([^)]*)\)\s*$", re.MULTILINE)


def latest_change(slug: str) -> tuple[str | None, str]:
    """Date and note of the newest change log entry, or (None, "") for a page without one."""
    entries = CHANGE_ROW.findall(hig_page.change_log(hig_page.page_markdown(slug)))
    if not entries:
        return None, ""
    when, note = max(entries, key=lambda entry: datetime.strptime(entry[0], "%B %d, %Y"))
    return datetime.strptime(when, "%B %d, %Y").date().isoformat(), note


def citing_sections() -> dict[str, list[str]]:
    """For each slug, the reference sections whose heading names it."""
    cited: dict[str, list[str]] = {}
    for reference in sorted(REPO.glob("skills/*/references/*.md")):
        for title, slugs in HEADING.findall(reference.read_text()):
            for slug in re.findall(r"`([a-z0-9-]+)`", slugs):
                cited.setdefault(slug, []).append(f"{reference.parent.parent.name}/{reference.name} § {title}")
    return cited


def main(arguments: list[str]) -> int:
    update = "--update" in arguments
    lock = json.loads(LOCK.read_text()) if LOCK.exists() else {"pages": {}, "shared_lines": {}}
    recorded: dict[str, str | None] = lock["pages"]
    slugs = [slug for slug, _, _ in hig_page.index_pages()]
    with ThreadPoolExecutor(hig_page.GREP_WORKERS) as pool:
        live = dict(zip(slugs, pool.map(latest_change, slugs)))

    cited = citing_sections()
    added = sorted(set(live) - set(recorded))
    removed = sorted(set(recorded) - set(live))
    changed = sorted(slug for slug in live if slug in recorded and live[slug][0] != recorded[slug])
    for slug in changed:
        when, note = live[slug]
        print(f"changed  {slug}: {recorded[slug]} -> {when}  {note}")
        for section in cited.get(slug, ["(no reference section cites this page)"]):
            print(f"           {section}")
    for slug in added:
        print(f"new      {slug} ({live[slug][0] or 'no change log'})")
    for slug in removed:
        print(f"removed  {slug}")
        for section in cited.get(slug, []):
            print(f"           {section}")

    drift = len(changed) + len(added) + len(removed)
    if update:
        lock["pages"] = {slug: live[slug][0] for slug in sorted(live)}
        lock["checked"] = date.today().isoformat()
        LOCK.write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n")
        print(f"recorded {len(live)} pages in {LOCK.name}")
        return 0
    print(f"{len(live)} pages read, {drift} differ from {LOCK.name} (last checked {lock.get('checked', 'never')})")
    return 1 if drift else 0


if __name__ == "__main__":
    if set(sys.argv[1:]) - {"--update"}:
        print(__doc__)
        sys.exit(2)
    try:
        sys.exit(main(sys.argv[1:]))
    except hig_page.HigFetchError as error:
        print(f"hig_drift: {error}", file=sys.stderr)
        sys.exit(2)
