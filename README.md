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
```

Both skills bundle two small scripts (Python 3, standard library only):

```bash
python3 scripts/hig_page.py list              # every HIG page
python3 scripts/hig_page.py tab-bars sheets   # current text of pages
python3 scripts/hig_page.py --changes toolbars
python3 scripts/contrast.py '#0066d6' '#ffffff'
```

The HIG is revised several times a year. `hig_page.py` reads the live pages, so an agent can check anything the condensed references do not settle.

## Limits

- The references are condensed from Apple's text. The component, pattern, Watch and system-experience files were produced by summarizing agents and have not been checked line by line.
- In `hig.css`, the system colors come from the HIG. Label, fill, background and material values are approximations, and the Dynamic Type recipe is untested on a physical iPhone.
- Safari and Home Screen web app guidance is general web knowledge, not HIG text.
- Tested once: each skill ran a build task and a review task against a no-skill baseline. Results were close to the baseline on keyword checks; the skills mainly added current APIs (iPhone Duo), HIG page citations and a consistent review format.

## License

MIT, see `LICENSE`. The license covers this repository's own text and code, not Apple's guidelines.

Not affiliated with or endorsed by Apple. The Human Interface Guidelines are Apple's; read the originals at developer.apple.com/design/human-interface-guidelines.
