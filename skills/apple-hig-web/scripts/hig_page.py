# @file: hig_page.py
# @desc: print live Apple HIG pages
"""Read Apple's Human Interface Guidelines straight from developer.apple.com.

Usage:
  python3 hig_page.py list                 # every page slug, grouped by section
  python3 hig_page.py tab-bars sheets      # full text of one or more pages
  python3 hig_page.py --changes tab-bars   # only the page's change log
  python3 hig_page.py --grep "scroll edge" # slugs whose text mentions a phrase

The site is a JavaScript app, so fetching the HTML returns nothing useful.
This reads the JSON the site itself loads. Standard library only.
"""

import json
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

BASE = "https://developer.apple.com/tutorials/data"
INDEX = BASE + "/index/design--human-interface-guidelines"
ROOT = "/design/human-interface-guidelines"


class HigFetchError(RuntimeError):
    pass


def fetch_json(url: str) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": "hig-page/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=40) as response:
            return json.load(response)
    except Exception as error:
        raise HigFetchError(f"could not load {url}: {error}") from error


def index_pages() -> list[tuple[str, str, str]]:
    """Return (slug, title, section) for every page in the guidelines."""
    pages: list[tuple[str, str, str]] = []

    def walk(node: dict, trail: tuple[str, ...]) -> None:
        title = node.get("title", "")
        path = node.get("path")
        if path and path.startswith(ROOT + "/"):
            pages.append((path.rsplit("/", 1)[-1], title, " > ".join(trail[1:])))
        for child in node.get("children", []):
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
    data = fetch_json(f"{BASE}{ROOT}/{slug}.json")
    refs = data.get("references", {})
    title = data.get("metadata", {}).get("title", slug)
    body = "\n".join(blocks(s.get("content"), refs) for s in data.get("primaryContentSections", []))
    return f"# {title}\nhttps://developer.apple.com{ROOT}/{slug}\n\n{inline(data.get('abstract'), refs)}\n{body}\n"


def change_log(markdown: str) -> str:
    marker = "## Change log"
    return markdown[markdown.index(marker):] if marker in markdown else "(no change log on this page)"


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "list":
        section = None
        for slug, title, trail in index_pages():
            if trail != section:
                section = trail
                print(f"\n[{section}]")
            print(f"  {slug}  —  {title}")
        return 0
    if argv[0] == "--grep":
        if len(argv) < 2:
            raise HigFetchError("--grep needs a phrase")
        needle = " ".join(argv[1:]).lower()
        slugs = [slug for slug, _, _ in index_pages()]
        with ThreadPoolExecutor(12) as pool:
            for slug, text in zip(slugs, pool.map(page_markdown, slugs)):
                hits = [line for line in text.splitlines() if needle in line.lower()]
                if hits:
                    print(f"{slug} ({len(hits)}): {hits[0][:160]}")
        return 0
    only_changes = argv[0] == "--changes"
    for slug in argv[1:] if only_changes else argv:
        text = page_markdown(slug)
        print(change_log(text) if only_changes else text)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except HigFetchError as error:
        print(f"hig_page: {error}", file=sys.stderr)
        sys.exit(1)
