# @file: csstokens.py
# @desc: read custom properties from CSS
"""Resolve CSS custom properties per appearance without a browser.

Enough of a parser for token files: comments, nested at-rules and style rules.
Used by check.py (contrast of the hig.css tokens) and evals/grade.py.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

COMMENT = re.compile(r"/\*.*?\*/", re.DOTALL)
VAR = re.compile(r"var\(\s*(--[\w-]+)\s*(?:,\s*([^()]*(?:\([^()]*\))?[^()]*))?\)")
LIGHT_DARK = re.compile(r"light-dark\(\s*((?:[^(),]|\([^()]*\))+),\s*((?:[^(),]|\([^()]*\))+)\)")
ROOT_SELECTORS = (":root", "html")


@dataclass(frozen=True)
class Rule:
    context: tuple[str, ...]
    selector: str
    declarations: dict[str, str]


@dataclass(frozen=True)
class Appearance:
    dark: bool = False
    more_contrast: bool = False


def declarations(body: str) -> dict[str, str]:
    found: dict[str, str] = {}
    for part in body.split(";"):
        name, colon, value = part.partition(":")
        if colon and name.strip():
            found[name.strip()] = value.strip()
    return found


def rules(css: str) -> list[Rule]:
    """Every style rule with the at-rule preludes that enclose it, in source order."""
    text = COMMENT.sub("", css)
    found: list[Rule] = []
    context: list[str] = []
    # Each open brace is either an at-rule (pushed on the stack) or a style rule (read to its end).
    stack: list[bool] = []
    position = start = 0
    while position < len(text):
        char = text[position]
        if char == "{":
            prelude = " ".join(text[start:position].split())
            if prelude.startswith("@") and not prelude.startswith(("@font-face", "@page", "@property")):
                context.append(prelude)
                stack.append(True)
                start = position + 1
            else:
                depth, end = 1, position + 1
                while end < len(text) and depth:
                    depth += {"{": 1, "}": -1}.get(text[end], 0)
                    end += 1
                found.append(Rule(tuple(context), prelude, declarations(text[position + 1 : end - 1])))
                position = end - 1
                start = end
        elif char == "}":
            if stack and stack.pop():
                context.pop()
            start = position + 1
        elif char == ";":
            start = position + 1
        position += 1
    return found


def applies(context: tuple[str, ...], appearance: Appearance) -> bool:
    """Whether a rule inside these at-rules is live on a desktop browser in this appearance."""
    for prelude in context:
        lowered = prelude.lower()
        if "prefers-color-scheme" in lowered and ("dark" in lowered) != appearance.dark:
            return False
        if "prefers-contrast" in lowered and not appearance.more_contrast:
            return False
        if re.search(r"prefers-reduced-(motion|transparency)|forced-colors|-webkit-touch-callout", lowered):
            return False
    return True


def tokens(css: str, appearance: Appearance = Appearance(), scope: str | None = None) -> dict[str, str]:
    """Custom properties on the root, plus those of one class scope (such as .hig-elevated) if given."""
    found: dict[str, str] = {}
    for selectors in (ROOT_SELECTORS, (scope,) if scope else ()):
        for rule in rules(css):
            names = [part.strip() for part in rule.selector.split(",")]
            if any(name in selectors for name in names) and applies(rule.context, appearance):
                found.update({name: value for name, value in rule.declarations.items() if name.startswith("--")})
    return found


def resolve(value: str, table: dict[str, str], appearance: Appearance = Appearance()) -> str:
    """Expand var() and light-dark() until a plain value is left."""
    for _ in range(20):
        expanded = VAR.sub(lambda match: table.get(match.group(1), match.group(2) or match.group(0)), value)
        expanded = LIGHT_DARK.sub(lambda match: match.group(2 if appearance.dark else 1).strip(), expanded)
        if expanded == value:
            break
        value = expanded
    return value.strip()


def enclosing(css: str, needle: str) -> list[tuple[str, ...]]:
    """At-rule preludes around every rule whose declarations mention needle."""
    return [rule.context for rule in rules(css) if any(needle in value for value in rule.declarations.values())]
