# Working in this repository

Two agent skills that carry Apple's Human Interface Guidelines: `apple-hig-native` for SwiftUI, UIKit and AppKit apps, `apple-hig-web` for web apps. The product is the text an agent reads. There is no application and no build step.

## Layout

```
skills/<skill>/SKILL.md      loaded when the skill triggers; rules, review format, checklist
skills/<skill>/references/   condensed HIG text, read on demand
skills/<skill>/scripts/      hig_page.py and contrast.py, identical in both skills
skills/apple-hig-web/assets/hig.css   design tokens for the web
evals/<skill>/               evals.json, triggers.json, files/ (inputs)
evals/grade.py               mechanical grader for eval outputs
scripts/check.py             offline consistency checks
scripts/hig_drift.py         compares live HIG change logs with hig.lock.json
scripts/csstokens.py         CSS custom property reader used by check.py and grade.py
hig.lock.json                change-log date per HIG page, and shared-line counts
workspaces/                  eval run outputs, gitignored
```

`npx skills add` copies only a `skills/<skill>` folder, so everything a skill needs at run time lives inside it. Evals and maintenance scripts stay outside.

## Commands

```bash
make qc                              # ruff format, ruff check, mypy, scripts/check.py
python3 scripts/check.py             # the offline checks alone
python3 scripts/check.py --update    # record shared-line counts after editing both copies
python3 scripts/hig_drift.py         # which HIG pages changed since hig.lock.json
python3 scripts/hig_drift.py --update
python3 evals/grade.py workspaces/<skill>-workspace/iteration-N
```

Run `make qc` before finishing any change. It must end with `ok:` and zero problems.

## Rules

- **Python 3.9.** The bundled scripts run on the `python3` that ships with macOS. Every Python file starts with `from __future__ import annotations` and uses the standard library only. `check.py` starts each bundled script under `/usr/bin/python3`.
- **Two copies of the scripts.** Edit `skills/apple-hig-native/scripts/`, then copy to `skills/apple-hig-web/scripts/`. The check fails if they differ.
- **Shared reference text.** About 290 lines are identical across the two skills (`components.md` and `component-rules.md`, the two patterns files, `technologies.md` and `apple-on-the-web.md`). Change a shared line in both files, then run `check.py --update`.
- **Section headings name their HIG page:** `## Sheets (HIG: sheets)` with the slug in backticks, several slugs separated by commas. Sections that are this repo's own synthesis, or Safari behavior, carry none. The `Contents:` line near the top of each reference lists the section titles in order.
- **Cite only real pages.** Every slug must be a key of `hig.lock.json`. Get slugs from `python3 skills/apple-hig-native/scripts/hig_page.py list`.
- **Facts come from the live page.** Read the page with `hig_page.py <slug>` before changing a rule or a number. Do not write HIG guidance from memory; it changed heavily in 2025 and 2026. API availability comes from the SDK's `.swiftinterface`, as `apple-hig-native/SKILL.md` describes.
- **`hig.css`.** Everything stays inside `@layer hig`. The Dynamic Type rule uses `:root`, not `html`, or it loses to the token block. Text tokens must hold 4.5:1 on every `--hig-bg*` token in light, dark and both increased-contrast appearances, including `.hig-elevated`; `check.py` computes this. When a value changes, update the comment beside it.
- **Metaheaders.** Code files start with `@file:` and `@desc:` lines (six words at most, no punctuation). Markdown and JSON do not.
- **SKILL.md.** Frontmatter is `name` then `description` only. The description limit is 1,024 characters and both are close to it. Keep the body under 500 lines and put detail in references.
- **Writing.** Plain sentences, no marketing words. State what a rule is and why. Keep `README.md` and this file under 150 lines.

## Updating for a new HIG revision

1. `python3 scripts/hig_drift.py` lists changed, new and removed pages and the sections that cite each.
2. For each, read `hig_page.py --changes <slug>` and the page, then edit the cited sections in both skills.
3. Update the edition wording in the reference headers and SKILL.md files if the edition moved.
4. `python3 scripts/hig_drift.py --update`, `python3 scripts/check.py --update`, then `make qc`.
5. Add an entry to `CHANGELOG.md`.

## Evals

`evals/README.md` explains the layout, how to run a case with and without a skill, and what the grader can and cannot tell you. When adding a case, add its assertions to `evals.json` and a suite with the same assertion texts to `evals/grade.py`; `check.py` compares the two. Run outputs go in `workspaces/`, which is not committed.

## Releases

No version is stored in the skills. Record changes in `CHANGELOG.md` and tag the commit (`v1.1.0`) so `npx skills update` users can see what changed.
