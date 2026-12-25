# @file: check.py
# @desc: offline consistency checks for repo
"""Check that the two skills are consistent with themselves and each other.

Usage: python3 scripts/check.py            # exit 1 if anything fails
       python3 scripts/check.py --update   # after reconciling shared text, record its new size

Offline and standard library only, so it runs anywhere, including the stock
macOS python3 (3.9). The live comparison with Apple's pages is hig_drift.py.
"""

from __future__ import annotations

import difflib
import itertools
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKILLS = sorted(path for path in (REPO / "skills").iterdir() if path.is_dir())
LOCK = REPO / "hig.lock.json"
# The native copy of the bundled scripts is the one that gets edited, so import that one.
sys.path[:0] = [str(REPO / "scripts"), str(REPO / "evals"), str(SKILLS[0] / "scripts")]

import grade
from contrast import contrast, parse
from csstokens import Appearance, resolve, rules, tokens

SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
HEADING_SLUGS = re.compile(r"\s*\(HIG: ([^)]*)\)\s*$")
COMMENT_PREFIX = {".py": "#", ".yml": "#", ".toml": "#", ".css": "/*", ".swift": "//", ".html": "<!--", "Makefile": "#"}
TYPE_STYLES = ("large-title", "title1", "title2", "title3", "headline", "body", "callout", "subhead", "footnote", "caption1", "caption2")
SURFACES = ("--hig-bg", "--hig-bg-2", "--hig-bg-3", "--hig-bg-grouped", "--hig-bg-grouped-2")
TEXT_TOKENS = ("--hig-label", "--hig-label-2", "--hig-accent-text", "--hig-destructive-text")
APPEARANCES = {
    "light": Appearance(),
    "dark": Appearance(dark=True),
    "more contrast, light": Appearance(more_contrast=True),
    "more contrast, dark": Appearance(dark=True, more_contrast=True),
}

failures: list[str] = []


def fail(message: str) -> None:
    failures.append(message)


def relative(path: Path) -> str:
    return str(path.relative_to(REPO))


def check_bundled_scripts() -> None:
    first, *others = SKILLS
    for script in sorted((first / "scripts").glob("*.py")):
        for other in others:
            twin = other / "scripts" / script.name
            if not twin.exists() or twin.read_bytes() != script.read_bytes():
                fail(f"{relative(twin)} differs from {relative(script)}: copy one over the other")
        interpreters = {sys.executable}
        if Path("/usr/bin/python3").exists():
            interpreters.add("/usr/bin/python3")
        for interpreter in sorted(interpreters):
            result = subprocess.run([interpreter, str(script), "--help"], capture_output=True, text=True, check=False)
            # contrast.py prints its usage on stderr and exits 2 when it gets no colors.
            if "Usage:" not in result.stdout + result.stderr or "Traceback" in result.stderr:
                fail(f"{relative(script)} does not start under {interpreter}: {result.stderr.strip()[-200:]}")


def check_frontmatter() -> None:
    for skill in SKILLS:
        text = (skill / "SKILL.md").read_text()
        match = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", text)
        if not match:
            fail(f"{relative(skill)}/SKILL.md: frontmatter must be exactly name then description")
            continue
        name, description = match.groups()
        if name != skill.name:
            fail(f"{relative(skill)}/SKILL.md: name {name!r} does not match its folder")
        if len(description) > 1024:
            fail(f"{relative(skill)}/SKILL.md: description is {len(description)} characters, the limit is 1024")
        if text.count("\n") > 500:
            fail(f"{relative(skill)}/SKILL.md: {text.count(chr(10))} lines, keep it under 500 and move detail to references")


def check_metaheaders() -> None:
    tracked = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=REPO, capture_output=True, text=True, check=True)
    for name in tracked.stdout.split():
        path = REPO / name
        prefix = COMMENT_PREFIX.get(path.suffix) or COMMENT_PREFIX.get(path.name)
        if not prefix or not path.exists():
            continue
        lines = [line for line in path.read_text().splitlines() if not line.startswith("#!")][:2]
        described = re.match(re.escape(prefix) + r" @desc: (.+?)(?: \*/| -->)?$", lines[1]) if len(lines) == 2 else None
        if len(lines) < 2 or not lines[0].startswith(f"{prefix} @file: {path.name}") or not described:
            fail(f"{name}: first two lines must be '{prefix} @file: {path.name}' and '{prefix} @desc: ...'")
        elif len(described.group(1).split()) > 6 or re.search(r"[.,;:!?]", described.group(1)):
            fail(f"{name}: @desc is at most six words with no punctuation")


def cited_slugs(text: str) -> set[str]:
    found: set[str] = set()
    for group in re.findall(r"\(HIG: ([^)]*)\)", text):
        found.update(re.findall(rf"`({SLUG})`", group))
    for line in text.splitlines():
        if "Cite the HIG page by slug" in line:
            found.update(re.findall(rf"`({SLUG})`", line.split("Others come from")[0]))
        listed = re.search(r"(?:<slug>` with|Useful slugs:)((?:\s*(?:or |and )?`" + SLUG + r"`,?)+)", line)
        if listed:
            found.update(re.findall(rf"`({SLUG})`", listed.group(1)))
        command = re.search(r"python3 (?:scripts/)?hig_page\.py (?:--changes )?((?:" + SLUG + r" ?)+)", line)
        if command and "--grep" not in line:
            found.update(word for word in command.group(1).split() if word != "list")
    return found


def check_slugs(lock: dict) -> None:
    known = set(lock["pages"])
    documents = [REPO / "README.md", *(skill / "SKILL.md" for skill in SKILLS), *REPO.glob("skills/*/references/*.md")]
    for document in documents:
        unknown = cited_slugs(document.read_text()) - known
        if unknown:
            fail(f"{relative(document)}: cites HIG pages that are not in hig.lock.json: {', '.join(sorted(unknown))}")


def sections(path: Path) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    title = None
    for line in path.read_text().splitlines():
        if line.startswith("## "):
            title = HEADING_SLUGS.sub("", line[3:]).strip()
            found[title] = []
        elif title is not None and len(line.strip()) > 40:
            found[title].append(line.strip())
    return found


def check_contents_lines() -> None:
    for reference in sorted(REPO.glob("skills/*/references/*.md")):
        listed = [line for line in reference.read_text().splitlines() if line.startswith("Contents: ")]
        if listed and listed[0][len("Contents: ") :].split(" · ") != list(sections(reference)):
            fail(f"{relative(reference)}: the Contents line does not match its section headings")


def shared_lines() -> tuple[dict[str, int], list[str]]:
    """Lines the two skills hold in common, and lines that were edited in only one of them."""
    counts: dict[str, int] = {}
    drifted: list[str] = []
    for first, second in itertools.combinations(SKILLS, 2):
        for ours, theirs in itertools.product(sorted(first.glob("references/*.md")), sorted(second.glob("references/*.md"))):
            mine, yours = sections(ours), sections(theirs)
            same = 0
            for title in set(mine) & set(yours):
                exact = set(yours[title])
                same += sum(line in exact for line in mine[title])
                for line in (line for line in mine[title] if line not in exact):
                    close = difflib.get_close_matches(line, [other for other in yours[title] if other not in mine[title]], n=1, cutoff=0.8)
                    if close:
                        drifted.append(f"{ours.name} and {theirs.name}, section {title}: one copy of a shared line changed\n      {line[:110]}\n      {close[0][:110]}")
            if same:
                counts[f"{ours.name} = {theirs.name}"] = same
    return counts, drifted


def check_shared_text(lock: dict, update: bool) -> None:
    counts, drifted = shared_lines()
    for message in drifted:
        fail(message)
    if update:
        lock["shared_lines"] = counts
        LOCK.write_text(json.dumps(lock, indent=2, sort_keys=True) + "\n")
        return
    for pair, recorded in lock.get("shared_lines", {}).items():
        if counts.get(pair, 0) < recorded:
            fail(f"{pair}: {recorded - counts.get(pair, 0)} shared lines now differ; make the same edit in both files, then run check.py --update")


def check_hig_css() -> None:
    path = REPO / "skills" / "apple-hig-web" / "assets" / "hig.css"
    css = path.read_text()
    name = relative(path)
    if css.count("{") != css.count("}"):
        fail(f"{name}: unbalanced braces")
    if "@layer hig {" not in css:
        fail(f"{name}: the rules must stay inside '@layer hig' so project styles win")
    for rule in rules(css):
        if "-apple-system-body" in rule.declarations.get("font", "") and rule.selector != ":root":
            fail(f"{name}: the Dynamic Type rule must use :root, or --hig-pt loses to the token block")
    dense = next((rule.declarations for rule in rules(css) if rule.selector == ".hig-dense"), {})
    missing = [style for style in TYPE_STYLES if f"--hig-{style}" not in dense or f"--hig-{style}-lh" not in dense]
    if missing:
        fail(f"{name}: .hig-dense leaves these text styles at the touch size: {', '.join(missing)}")
    for label, appearance in APPEARANCES.items():
        for scope in (None, ".hig-elevated"):
            table = tokens(css, appearance, scope)
            where = f"{label}{', elevated' if scope else ''}"
            value = {token: resolve(table[token], table, appearance) for token in table}
            pairs = [(text, surface) for text in TEXT_TOKENS for surface in SURFACES]
            for text, surface in pairs:
                ratio = contrast(value[text], value[surface])
                if ratio < 4.5:
                    fail(f"{name}: {text} on {surface} is {ratio:.2f}:1 in {where}")
            ratio = contrast("#ffffff", value["--hig-accent-fill"])
            if ratio < 4.5:
                fail(f"{name}: white on --hig-accent-fill is {ratio:.2f}:1 in {where}")
            opacity = [parse(value[f"--hig-material-{weight}"])[3] for weight in ("thin", "regular", "thick")]
            if opacity != sorted(opacity):
                fail(f"{name}: materials must get more opaque from thin to thick in {where}, got {opacity}")


def check_evals() -> None:
    for skill in SKILLS:
        folder = REPO / "evals" / skill.name
        data = json.loads((folder / "evals.json").read_text())
        if data.get("skill_name") != skill.name:
            fail(f"{relative(folder)}/evals.json: skill_name does not match")
        for case in data["evals"]:
            label = f"{relative(folder)}/evals.json, eval {case['id']} ({case['name']})"
            for file in case["files"]:
                if not (REPO / file).is_file():
                    fail(f"{label}: missing input file {file}")
            suite = grade.SUITES.get((skill.name, case["name"]))
            if suite is None:
                fail(f"{label}: evals/grade.py has no suite for it")
            elif [text for text, _ in suite] != case["assertions"]:
                fail(f"{label}: assertions differ from the suite in evals/grade.py")
        triggers = json.loads((folder / "triggers.json").read_text())
        wanted = sum(entry["should_trigger"] for entry in triggers)
        if not 0 < wanted < len(triggers):
            fail(f"{relative(folder)}/triggers.json: needs queries that should trigger and queries that should not")


def check_doc_length() -> None:
    for name in ("README.md", "AGENTS.md"):
        path = REPO / name
        if not path.exists():
            fail(f"{name} is missing")
        elif path.read_text().count("\n") > 150:
            fail(f"{name}: over 150 lines")


def main(arguments: list[str]) -> int:
    update = "--update" in arguments
    lock = json.loads(LOCK.read_text())
    check_bundled_scripts()
    check_frontmatter()
    check_metaheaders()
    check_slugs(lock)
    check_contents_lines()
    check_shared_text(lock, update)
    check_hig_css()
    check_evals()
    check_doc_length()
    for message in failures:
        print(f"FAIL  {message}")
    counts, _ = shared_lines()
    print(f"{'failed' if failures else 'ok'}: {len(SKILLS)} skills, {len(lock['pages'])} HIG pages on record, {sum(counts.values())} shared lines, {len(failures)} problems")
    return 1 if failures else 0


if __name__ == "__main__":
    if set(sys.argv[1:]) - {"--update"}:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
