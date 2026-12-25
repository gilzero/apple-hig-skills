# Changelog

## 1.1.0 (2026-12-25)

Fixed

- `hig_page.py` crashed at import on Python 3.9, the `python3` that ships with macOS.
- `hig.css`: on iPhone the type scale came out 6.25% too large, because the Dynamic Type rule used `html` and lost to the `:root` token block.
- `hig.css`: `.hig-dense` left Caption 1 and Caption 2 at the touch sizes. They are now 10/13, as on the Mac.
- `hig.css` contrast: white on the dark `--hig-accent-fill` (4.39:1), and the dark accent and destructive text colors on the elevated grays, were under 4.5:1. The increased-contrast appearances now also set `--hig-accent-fill`, `--hig-material-thick` and a visible `--hig-material-edge`.
- `contrast.py` printed a stack trace for a color it could not read and ignored the alpha of a background.
- `hig_page.py`: `--changes` with no page exited silently, one failed page aborted `--grep`, and `list` printed empty section headers.
- One shared line had drifted between `navigation.md` and `layout-and-navigation.md`.
- The web skill presented `prefers-reduced-transparency` as the answer to Reduce Transparency. Safari does not support that query, so the skill now says glass must be readable by default, and `hig.css` makes the scroll edge solid under `prefers-contrast: more` as well.

Changed

- `hig.css` now sits in a cascade layer named `hig`, so a project's own rules override it without a specificity fight. It also handles forced colors.
- Text on a gray fill is documented as `--hig-label`; accent-colored text there is about 4:1.
- Every reference section heading names its HIG page slug.
- `iphone-duo.md` lists which Duo APIs need OS 27.1, from the Xcode 27.3 SDK.
- `contrast.py` reads `rgb()` values and shows a translucent background over white and over black, or over `--over <color>`.
- `hig_page.py` retries dropped connections, and `--grep` keeps pages for 12 hours (`--fresh` to bypass).
- Evals moved out of the skill folders to `evals/`, with their input files and grader now in the repository.

Added

- Two harder eval cases per skill, trigger query sets, and a grader that scopes cues to one finding, parses HTML and CSS, and computes contrast.
- `scripts/check.py`, `scripts/hig_drift.py`, `hig.lock.json`, a `Makefile` and a GitHub Actions workflow.
- `AGENTS.md` and this file.

## 1.0.0 (2026-12-25)

- First release: `apple-hig-native` and `apple-hig-web`, for the September–October 2026 edition of the HIG.
