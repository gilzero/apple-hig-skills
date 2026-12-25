# @file: hig_page.py
# @desc: print live Apple HIG pages
"""Read Apple's Human Interface Guidelines straight from developer.apple.com.

Usage:
  python3 hig_page.py list                 # every page slug, grouped by section
  python3 hig_page.py tab-bars sheets      # full text of one or more pages
  python3 hig_page.py --changes tab-bars   # only the page's change log
  python3 hig_page.py --grep "scroll edge" # slugs whose text mentions a phrase
  python3 hig_page.py --grep --fresh "scroll edge"  # the same, ignoring the cache

The site is a JavaScript app, so fetching the HTML returns nothing useful.
This reads the JSON the site itself loads. Page text and change logs are always
live. --grep reads every page, so it keeps each for 12 hours in the system
temp folder. Standard library only, Python 3.9 or later.
"""

from __future__ import annotations

import http.client
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BASE = "https://developer.apple.com/tutorials/data"
INDEX = BASE + "/index/design--human-interface-guidelines"
ROOT = "/design/human-interface-guidelines"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
ATTEMPTS = 3
CACHE_DIR = Path(tempfile.gettempdir()) / "hig-page-cache"
CACHE_SECONDS = 12 * 60 * 60
GREP_WORKERS = 6

cache_is_writable = True


class HigFetchError(RuntimeError):
    pass


def fetch_json(url: str) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": "hig-page/1.1"})
    failure: Exception | None = None
    for attempt in range(ATTEMPTS):
        if attempt:
            time.sleep(attempt * 1.5)
        try:
            with urllib.request.urlopen(request, timeout=40) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code == 404:
                raise HigFetchError(f"no page at {url} (run `hig_page.py list` for the slugs)") from error
            if error.code < 500:
                raise HigFetchError(f"could not load {url}: {error}") from error
            failure = error
        except (OSError, http.client.HTTPException, ValueError) as error:
            # Dropped connections and truncated bodies are usually gone on the next try.
            failure = error
    raise HigFetchError(f"could not load {url} after {ATTEMPTS} attempts: {failure}") from failure


def index_pages() -> list[tuple[str, str, str]]:
    """Return (slug, title, section) for every page in the guidelines."""
    pages: list[tuple[str, str, str]] = []

    def walk(node: dict, trail: tuple[str, ...]) -> None:
        title = node.get("title", "")
        path = node.get("path") or ""
        children = node.get("children", [])
        # A page that has children opens its own section, so it is listed under its own name.
        section = trail + (title,) if children else trail
        if path.startswith(ROOT + "/"):
            pages.append((path.rsplit("/", 1)[-1], title, " > ".join(section[1:])))
        for child in children:
            walk(child, trail + (title,))

    for node in fetch_json(INDEX)["interfaceLanguages"]["swift"]:
        walk(node, ())
    return pages


def inline(items: list | None, refs: dict) -> str:
    text = ""
    for item in items or []:
        kind = item.get("type")
        if kind == "text":
            text += item.get("text", "")
        elif kind == "codeVoice":
            text += "`" + item.get("code", "") + "`"
        elif kind in ("strong", "inlineHead"):
            text += "**" + inline(item.get("inlineContent"), refs) + "**"
        elif kind in ("emphasis", "newTerm"):
            text += "*" + inline(item.get("inlineContent"), refs) + "*"
        elif kind == "reference":
            ref = refs.get(item.get("identifier"), {})
            text += ref.get("title") or inline(item.get("overridingTitleInlineContent"), refs)
        elif kind == "image":
            # Swatches and spec art carry their value only in alt text.
            alt = refs.get(item.get("identifier"), {}).get("alt", "")
            if alt and len(alt) <= 40:
                text += alt
        else:
            text += inline(item.get("inlineContent"), refs)
    return text


def blocks(items: list | None, refs: dict) -> str:
    out: list[str] = []
    for block in items or []:
        kind = block.get("type")
        if kind == "heading":
            out.append("\n" + "#" * block.get("level", 2) + " " + block.get("text", ""))
        elif kind == "paragraph":
            out.append(inline(block.get("inlineContent"), refs))
        elif kind in ("unorderedList", "orderedList"):
            for entry in block.get("items", []):
                out.append("- " + blocks(entry.get("content"), refs).strip().replace("\n", "\n  "))
        elif kind == "aside":
            label = block.get("name") or block.get("style", "note")
            out.append("> " + label + ": " + blocks(block.get("content"), refs).strip())
        elif kind == "table":
            for row in block.get("rows", []):
                cells = (blocks(cell, refs).strip().replace("\n", " ") for cell in row)
                out.append("| " + " | ".join(cells) + " |")
        elif kind == "codeListing":
            out.append("```\n" + "\n".join(block.get("code", [])) + "\n```")
        elif kind == "tabNavigator":
            for tab in block.get("tabs", []):
                out.append("[" + tab.get("title", "") + "]")
                out.append(blocks(tab.get("content"), refs))
        elif kind == "row":
            for column in block.get("columns", []):
                out.append(blocks(column.get("content"), refs))
        elif kind == "links":
            titles = (refs.get(i, {}).get("title", "") for i in block.get("items", []))
            out.append("Links: " + ", ".join(t for t in titles if t))
        elif "content" in block:
            out.append(blocks(block.get("content"), refs))
    return "\n".join(line for line in out if line.strip())


def page_markdown(slug: str) -> str:
    if not SLUG.fullmatch(slug):
        raise HigFetchError(f"not a page slug: {slug!r} (slugs look like tab-bars; run `hig_page.py list`)")
    data = fetch_json(f"{BASE}{ROOT}/{slug}.json")
    refs = data.get("references", {})
    title = data.get("metadata", {}).get("title", slug)
    body = "\n".join(blocks(s.get("content"), refs) for s in data.get("primaryContentSections", []))
    return f"# {title}\nhttps://developer.apple.com{ROOT}/{slug}\n\n{inline(data.get('abstract'), refs)}\n{body}\n"


def cached_markdown(slug: str, fresh: bool) -> str:
    """Page text for --grep: a recent copy from the temp folder, else live."""
    global cache_is_writable
    path = CACHE_DIR / f"{slug}.md"
    if not fresh and SLUG.fullmatch(slug):
        try:
            if time.time() - path.stat().st_mtime < CACHE_SECONDS:
                return path.read_text(encoding="utf-8")
        except FileNotFoundError:
            pass
    text = page_markdown(slug)
    if cache_is_writable:
        try:
            CACHE_DIR.mkdir(parents=True, exist_ok=True)
            partial = path.with_suffix(f".{os.getpid()}.part")
            partial.write_text(text, encoding="utf-8")
            os.replace(partial, path)
        except OSError as error:
            cache_is_writable = False
            print(f"hig_page: cache off, {CACHE_DIR} is not writable ({error})", file=sys.stderr)
    return text


def change_log(markdown: str) -> str:
    marker = "## Change log"
    return markdown[markdown.index(marker) :] if marker in markdown else "(no change log on this page)"


def print_index() -> int:
    section = None
    for slug, title, trail in index_pages():
        if trail != section:
            section = trail
            print(f"\n[{section}]")
        print(f"  {slug}  —  {title}")
    return 0


def print_matches(needle: str, fresh: bool) -> int:
    slugs = [slug for slug, _, _ in index_pages()]

    def load(slug: str) -> str | HigFetchError:
        try:
            return cached_markdown(slug, fresh)
        except HigFetchError as error:
            return error

    unread: list[str] = []
    with ThreadPoolExecutor(GREP_WORKERS) as pool:
        for slug, text in zip(slugs, pool.map(load, slugs)):
            if isinstance(text, HigFetchError):
                unread.append(slug)
                continue
            hits = [line for line in text.splitlines() if needle in line.lower()]
            if hits:
                print(f"{slug} ({len(hits)}): {hits[0][:160]}")
    if unread:
        raise HigFetchError(f"{len(unread)} of {len(slugs)} pages could not be loaded and were not searched: {', '.join(unread)}")
    return 0


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    fresh = "--fresh" in argv
    argv = [argument for argument in argv if argument != "--fresh"]
    command, rest = (argv[0], argv[1:]) if argv else ("", [])
    if command == "list":
        return print_index()
    if command == "--grep":
        if not rest:
            raise HigFetchError("--grep needs a phrase")
        return print_matches(" ".join(rest).lower(), fresh)
    only_changes = command == "--changes"
    if command.startswith("--") and not only_changes:
        raise HigFetchError(f"unknown option {command} (see --help)")
    slugs = rest if only_changes else argv
    if not slugs:
        raise HigFetchError("give at least one page slug, such as tab-bars")
    for slug in slugs:
        text = page_markdown(slug)
        print(change_log(text) if only_changes else text)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except HigFetchError as error:
        print(f"hig_page: {error}", file=sys.stderr)
        sys.exit(1)
