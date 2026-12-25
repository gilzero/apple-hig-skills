# Apple HIG skills

Two agent skills that apply Apple's Human Interface Guidelines (September–October 2026 edition: Liquid Glass, iOS 27, iPhone Duo, iPad windowing, Mac touch displays) to real design, build and review work.

| Skill | Use it for |
|---|---|
| `apple-hig-native` | SwiftUI, UIKit and AppKit apps on iPhone, iPhone Duo, iPad, Mac and Apple Watch |
| `apple-hig-web` | Web apps and sites that should feel right on Apple devices, in any framework |

They work with Claude Code, Codex, Cursor and other agents that read `SKILL.md` skills.

## Install

```bash
# both skills, choosing the agent interactively
npx skills add gilzero/apple-hig-skills

# one skill
npx skills add gilzero/apple-hig-skills --skill apple-hig-native
npx skills add gilzero/apple-hig-skills --skill apple-hig-web

# for every project on this machine
npx skills add gilzero/apple-hig-skills -g

# see what the repo offers without installing
npx skills add gilzero/apple-hig-skills --list
```

`bunx skills add …` works the same way. To install by hand, copy a folder from `skills/` into `~/.claude/skills/` (or your agent's skills folder).

Update later with `npx skills update`.

## Example prompts

The skills load on their own when a request matches; you do not need to name them.

Native apps (`apple-hig-native`):

- "Design the navigation for a habit tracker that ships on iPhone, iPad, Mac and Apple Watch, then write the SwiftUI skeleton."
- "Review `RootView.swift` against the HIG before I submit to App Review."
- "Port this iPhone app to the Mac. What has to change besides the layout?"
- "Make this screen work on iPhone Duo, open and closed."
- "Should deleting a note use an alert, an action sheet or undo?"
- "Plan the watch app and complication for my running app. What should I leave on the phone?"
- "Is my settings screen HIG compliant? It has a Dark Mode toggle."

Web apps (`apple-hig-web`):

- "Build a recipe app shell that feels native on iPhone and still works on a desktop browser."
- "Review this page against the HIG. It should feel like an iOS app."
- "Add a bottom tab bar and a sheet to my SvelteKit app, with safe areas handled."
- "Restyle my dashboard with Apple-style glass bars without hurting contrast."
- "Make this PWA respect Dynamic Type, Dark Mode and Reduce Motion."
- "Port the tokens in `hig.css` into my Tailwind theme."

## What is inside

```
skills/
  apple-hig-native/
    SKILL.md            rules that decide most cases, review format, checklist
    references/         foundations, navigation, iPhone and iPad, iPhone Duo, Mac,
                        Watch, components, patterns, inputs, icons, system
                        experiences, technologies, other platforms
    scripts/            hig_page.py, contrast.py
  apple-hig-web/
    SKILL.md            HIG-to-web translation table, rules, review format, checklist
    references/         layout and navigation (with markup and CSS), Apple on the
                        web, component rules, patterns and writing
    assets/hig.css      type scale, system colors, materials, safe areas, settings queries
    scripts/            hig_page.py, contrast.py
evals/                  test prompts, input files, trigger queries and the grader
scripts/                check.py and hig_drift.py, for maintaining this repo
hig.lock.json           the HIG change-log dates the references were last checked against
```

Only the `skills/` folders are installed. Every section heading in a reference names its HIG page, for example `## Sheets (HIG: sheets)`, so a rule can be cited or looked up in one step.

Both skills bundle two small scripts (Python 3.9 or later, standard library only, so the `python3` that ships with macOS runs them):

```bash
python3 scripts/hig_page.py list                # every HIG page
python3 scripts/hig_page.py tab-bars sheets     # current text of pages
python3 scripts/hig_page.py --changes toolbars  # what changed and when
python3 scripts/hig_page.py --grep "scroll edge"
python3 scripts/contrast.py '#0066d6' '#ffffff'
python3 scripts/contrast.py 'rgb(60 60 67 / 0.6)' '#f2f2f7'
```

The HIG is revised several times a year. `hig_page.py` reads the live pages, so an agent can check anything the condensed references do not settle. `--grep` keeps the pages it reads for 12 hours in the system temp folder; `--fresh` skips that copy.

## Maintaining

```bash
make qc      # ruff, mypy, then scripts/check.py
make drift   # compare Apple's live change logs with hig.lock.json
```

`scripts/check.py` runs offline. It fails when:

- the two copies of the bundled scripts differ, or do not start under the stock macOS `python3`
- a cited HIG page is not in `hig.lock.json`
- a line the two skills share has been edited in only one of them
- a text token in `hig.css` drops below 4.5:1 on a background token, in any of the four appearances
- the eval files and the grader disagree

`scripts/hig_drift.py` lists the HIG pages whose change log has moved since the last check, with the reference sections that cite each one. After updating those sections, run it with `--update`. A GitHub Actions workflow runs the checks on every push and the drift report weekly.

Evals are described in `evals/README.md`.

## Limits

- The references are condensed from Apple's text. The component, pattern, Watch and system-experience files were produced by summarizing agents and have not been checked line by line. On 2026-12-25 the sizes in the widget, Live Activity and complication tables, and the text, target and contrast minimums, were compared with the live pages and matched.
- In `hig.css`, the system colors come from the HIG. Label, fill, background and material values are approximations. The cascade was checked in Chrome in all four appearances; the Dynamic Type rule only takes effect in Safari on iPhone and iPad and has not been run on a physical device.
- Safari and Home Screen web app guidance is general web knowledge, not HIG text.
- The evals are small: four tasks per skill, graded mechanically, one run each. On `claude-fable-5-2` with web access, a no-skill baseline matched the skill on three of the four newer cases. Details are in `evals/README.md`.

## License

MIT, see `LICENSE`. The license covers this repository's own text and code, not Apple's guidelines.

Not affiliated with or endorsed by Apple. The Human Interface Guidelines are Apple's; read the originals at developer.apple.com/design/human-interface-guidelines.
