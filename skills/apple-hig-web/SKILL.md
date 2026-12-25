---
name: apple-hig-web
description: Apply Apple's current Human Interface Guidelines (2026 edition, Liquid Glass era) to web apps and websites, translating them into HTML, CSS and browser behavior. Use whenever a web UI should feel at home on iPhone, iPad or Mac, or should have Apple-quality structure and polish, such as "make it feel like a native iOS app", "Apple-style" or "iOS-like" design, a PWA or Home Screen web app, a mobile web app with a bottom tab bar, sheets or a sidebar, safe areas and the notch or Dynamic Island, Dynamic Type and system fonts on the web, system colors and dark mode, glass or frosted bars, 44px touch targets, a web view inside an iOS or Mac app, Sign in with Apple or Apple Pay buttons on a site, or reviewing a web interface against the HIG. Use it for any framework (Svelte, React, Vue, plain HTML, Tailwind) even when the HIG is not named but an Apple look or iOS-native feel is wanted. Not for native SwiftUI, UIKit or AppKit apps (use apple-hig-native), and not for Material Design or Android-style UI.
---

# Apple HIG for the web

Apple's Human Interface Guidelines are written for native apps, but most of what they say is about people: how far the screen is from the eye, how big a fingertip is, where a thumb reaches, what a person expects a tab or a sheet to do. Those rules apply to a web app unchanged. What changes is the mechanism: there are no system components to inherit behavior from, so the page has to supply it.

This skill gives you the rules (September–October 2026 edition of the HIG) and their translation into HTML and CSS.

Two cautions shape everything here:

- **Your memory of the HIG is probably out of date.** Since 2025 it was rewritten around Liquid Glass: floating bars with no opaque backgrounds, content running edge to edge beneath them, navigation bars merged into toolbars, new system color values. Prefer what is written here, and read the live page when it matters.
- **Translate the intent; do not counterfeit the platform.** The goal is a web app that follows the same conventions, not one that pretends to be iOS. Do not imitate system alerts, permission prompts or the status bar, do not serve Apple's fonts or SF Symbols (the license does not allow it), and do not force an iPhone look onto people using Android or Windows. A good result is recognizably the same product everywhere and feels right on Apple devices.

## How to work

1. **Establish the brief.** What is the product, who uses it on what (phone browser, Home Screen web app, desktop Safari, a web view inside a native app), and is this a new build, a restyle or a review? Read the project's stack and existing styles before proposing anything, and work inside its framework and conventions.
2. **Read `references/layout-and-navigation.md`** for structure and markup, and the other references as the task calls for them (table below).
3. **Building or restyling: start from `assets/hig.css`.** It holds the type scale, system colors in all four appearances, semantic colors, materials, safe-area variables and the settings media queries. Copy it into the project (or port the variables into the project's theme, such as a Tailwind `@theme` block) and build on the variables instead of hard-coding values. Its rules sit in a cascade layer named `hig`, so anything the project writes outside a layer overrides them. For a single-file page the core is the `:root` block, the four settings queries, the Dynamic Type rule, the `html` and `body` rules and `.hig-glass`.
4. **Structure first**: navigation container per width, where the primary action goes, then content. Then type, color and materials. Then states, motion and settings.
5. **Check** against the checklist at the end, in a narrow and a wide viewport, light and dark, and say what you could not verify (a real device, a screen reader).

**Reviewing** skips step 3. This file and `layout-and-navigation.md` cover most findings; walk the checklist at the end against the code, then open `apple-on-the-web.md` for Safari behavior and search (do not read in full) `component-rules.md` and `patterns-and-writing.md` for the controls and flows actually on the page.

Explain decisions by the rule behind them and name the HIG page. When a request departs from the HIG, do it if it is the person's product decision, and say which guideline it departs from and what it costs.

## The translation

| HIG concept | On the web |
|---|---|
| Points | CSS px, one to one |
| Size classes (compact, regular) | Width media queries for the app shell, container queries for components inside it; never user-agent or device checks |
| Safe area | `viewport-fit=cover` plus `env(safe-area-inset-*)` on anything fixed or touching an edge |
| Dynamic Type | `font: -apple-system-body` on `:root`, for iPhone and iPad only (on the Mac the keyword is 13px), with sizes as multiples of `--hig-pt`; `hig.css` has the recipe. Zoom never disabled; layout reflows at 200% |
| System fonts | `font-family: system-ui, -apple-system`; `ui-rounded`, `ui-serif`, `ui-monospace`. Never ship the SF or New York font files |
| Text styles | The `--hig-*` scale: body 17/22, headline 17/22 semibold, title 28/34 down to caption 11/13 |
| System and semantic colors | The `--hig-*` color variables: label levels, fills, backgrounds, separator, and one accent |
| Dark Mode | `color-scheme: light dark` and `prefers-color-scheme`; follow the system by default |
| Increase Contrast | `prefers-contrast: more` with stronger colors and opaque surfaces |
| Reduce Transparency | `prefers-reduced-transparency: reduce` turns glass solid. Safari does not support this query (checked December 2026), so on iPhone and Mac the setting never reaches the page: keep text on glass readable by default, and make glass near solid under `prefers-contrast: more`, which Safari does report |
| Reduce Motion | `prefers-reduced-motion: reduce` replaces movement with fades |
| Liquid Glass | `backdrop-filter` blur and saturation, a hairline highlight edge and a soft shadow, on floating controls only |
| Scroll edge effect | `.hig-scroll-edge`: a fixed strip that fades and lightly blurs content passing under a bar, instead of an opaque bar |
| Hit target 44 pt (28 pt on Mac) | `min-width` and `min-height` under `(pointer: coarse)`, 28px with a fine pointer |
| Tab bar | `<nav>` of links, floating at the bottom in compact width, at the top or as a sidebar in regular width |
| Sidebar and split view | CSS grid columns that collapse to a stack of pages with real URLs |
| Sheet | `<dialog>` with `showModal()`: bottom sheet in compact width, centered card in regular width |
| Alert | `<dialog role="alertdialog">`; never `alert()` or `confirm()` |
| Menu, context menu, popover | The `popover` attribute with menu roles |
| SF Symbols | An open icon set with consistent weight and filled variants; same standard meanings |
| Haptics | Not available in Safari on iPhone; rely on visible feedback |
| App icon | `apple-touch-icon` 180×180, full-bleed square, no rounding or effects |

## The rules that decide most cases

**Two layers.** Content fills the viewport edge to edge. Navigation and controls float above it as glass. Bars have no opaque background and no border line; content scrolls beneath them and a scroll edge effect keeps them legible. Glass is for the floating control layer only: cards, list rows and page sections are content and use plain background colors.

**Lay out from space.** One column and a bottom tab bar when narrow; sidebar or top tabs, split views and popovers when wide. The same functions exist at every width. Constrain line length and add columns as the window grows instead of stretching.

**Tabs navigate, toolbars act.** Three to five labeled tabs with icons, always visible, never disabled, no actions among them. Each view has one primary action, trailing, and it is the only tinted control in the bars. Back is a chevron, Close is an ✕, and the in-page back agrees with the browser's.

**Sizes.** Touch: body text 17px (16px floor, 11px absolute minimum), targets 44×44px, about 12px between bordered controls and 24px between bare ones. Fine pointer: targets 28px and body 13px in a dense tool, about 36px and normal body size in a reading or consumer app. Form fields at least 16px so iOS does not zoom.

**Type.** System font, the HIG scale, weights Regular to Bold (never Light or Thin). Hierarchy from weight, size and label color level. Everything scales with the reader's text size and reflows instead of truncating.

**Color.** Semantic variables by role, one accent that means "interactive", used sparingly. Text contrast at least 4.5:1 (3:1 for 18px and up, or bold); check with `python3 scripts/contrast.py <text> <background>`, which takes hex or `rgb()` values and shows a translucent background over white and over black. Apple's system colors are fill colors and sit near 3.5:1 as text on white, so colored labels and links use `--hig-accent-text` and `--hig-destructive-text`, white text goes on `--hig-accent-fill`, and text on a gray fill uses `--hig-label`. Never color alone for state. Follow the system appearance; if the product must offer a theme switch, default it to "System". Dark is not an inversion: surfaces in front get lighter.

**Respect settings.** Six queries every time: `prefers-color-scheme`, `prefers-contrast`, `prefers-reduced-transparency`, `prefers-reduced-motion`, `(hover: hover)`, `(pointer: coarse)`. `assets/hig.css` wires the first four to the variables.

**Interaction.** Controls are real controls: `<button>` for actions, `<a>` for navigation, labeled form fields. Every control has pressed and focus-visible states, and hover only where hover exists. Every gesture has a button alternative. Nothing dismisses itself on a timer if the person needs to read or act on it. Keyboard reaches everything; Escape closes overlays; browser shortcuts are left alone.

**Modality.** Alerts only for critical decisions, with a title that says what happens, verb buttons, Cancel leading and never a destructive default. For delete: if it can be undone, do it and offer Undo; if not and the person chose Delete deliberately, confirm in an action sheet that names the item; save alerts for loss the person did not expect. Sheets hold one scoped task, have Cancel, and never stack (an alert may appear over a sheet). Popovers only in regular width.

**Motion.** Short, purposeful, interruptible, following the gesture's direction. None on actions people repeat constantly. Never the only signal.

**Words.** Verb labels in title case ("Add to Cart"); alert buttons are the HIG's one exception, in sentence case, which only differs for labels of two or more words. No "Error", "Oops", "Yes", "No", "Click here". In forms, keep the confirm button disabled until required fields are filled, check a field when the person leaves it, not on every keystroke, and put the error beside the field saying how to fix it. "Tap" on touch, "click" with a pointer, or avoid both ("Select").

**Ask late.** No splash screen. Notification, location and camera permission only from a button the person taps, after saying why. Sign-in only when a feature needs it.

## Which reference to read

| Read | When |
|---|---|
| `references/layout-and-navigation.md` | Almost always: page shell, width-query size classes, routing, tab bar, sidebar, split view, toolbar, scroll edge effect, search, sheets, alerts, menus, buttons, lists, with markup and CSS |
| `references/apple-on-the-web.md` | Safari and device behavior: safe areas, Dynamic Type, keyboard and input zoom, touch, Home Screen web apps and icons, fonts and symbols licensing, web views in native apps, iPhone Duo and resizing, Mac Safari, what the web cannot do, plus Apple's rules for Sign in with Apple, Apple Pay and Maps |
| `references/component-rules.md` | The full HIG rule set for a specific control: alerts, action sheets, menus, context menus, pop-up and pull-down buttons, popovers, lists, text fields, toggles, pickers, segmented controls, sliders, progress, page controls, disclosure |
| `references/patterns-and-writing.md` | Flows and copy: loading, onboarding, feedback, modality, search, settings, forms, accounts, help, charts, writing style, inclusion, right-to-left, branding, generative AI features |
| `assets/hig.css` | The tokens. Read it before writing any color, type or material values |

Each section heading in the references names its HIG page slug, ready to cite or to pass to the script. For anything the references do not settle, read Apple's text directly. The site is a JavaScript app, so fetch pages with the bundled script, not by URL:

```bash
python3 scripts/hig_page.py list                # all page slugs
python3 scripts/hig_page.py tab-bars color      # full current text of pages
python3 scripts/hig_page.py --changes materials # what changed and when
python3 scripts/hig_page.py --grep "contrast"   # which pages mention a phrase
```

If these skills are installed, use them alongside: a current web-platform reference for browser API details, `emil-apple-design` for gesture physics and spring motion, `emil-touch-and-accessibility` and `emil-mobile-native` for deeper mobile web fixes, `wcag-audit-patterns` for a formal accessibility audit.

## Glass, done honestly

CSS cannot reproduce Liquid Glass, which refracts and responds to light and motion. It can do what the material is for: show that controls float above content.

- Use the `.hig-glass` recipe (translucent fill, blur with saturation, hairline light edge, soft shadow) on tab bars, toolbar groups, floating buttons, sidebars and overlays.
- Shape floating bars as capsules or generously rounded rectangles, inset from the screen edges. Controls inside a glass container use a radius concentric with it (inner radius = outer radius − padding).
- Keep glass monochrome. Tint only the primary action's background.
- Over photos or video use a clearer fill and put a 35% dark layer behind it when the media is bright.
- Do not put glass on content: no frosted cards, no glass list rows, no glass page sections. This is the most common mistake, and the one the HIG is most direct about.
- Blur is expensive. A few small glass surfaces are fine; a full-screen blurred layer that repaints on scroll is not.
- Honor Reduce Transparency and Increase Contrast with solid surfaces and visible borders.

## Reviewing a web interface

Report findings in this form, most serious first:

```
## HIG review: <what was reviewed> (<viewports and devices considered>)

<Verdict in one or two sentences, with the count per level>

### Must fix
1. **<Short problem>** — <where: file:line, selector or screen>
   Guideline: <the rule in one sentence> (HIG: <page slug>)
   Fix: <the specific change, with CSS or markup when short>

### Should fix
...

### Consider
...

### Not verified
<what needs a real device, assistive technology, or files you were not given>
```

Must fix: blocks someone or breaks an Apple requirement. That covers zoom disabled, unreadable contrast, function missing at some width, controls that are not real controls (a `div` with a click handler), actions revealed only on hover, state shown by color alone, unlabeled icon controls, and Apple's rules on Sign in with Apple, Apple Pay, fonts and symbols. Should fix: breaks a convention people will notice. Consider: polish, and things outside the brief such as a missing Home Screen setup.

One cause is one finding: list every place it shows up under it instead of repeating it. Report only what you can point to.

Cite the HIG page by slug. The ones reviews use most: `layout`, `color`, `dark-mode`, `typography`, `materials`, `accessibility`, `motion`, `writing`, `tab-bars`, `toolbars`, `sidebars`, `split-views`, `search-fields`, `sheets`, `alerts`, `action-sheets`, `menus`, `popovers`, `buttons`, `lists-and-tables`, `text-fields`, `toggles`, `entering-data`, `feedback`, `loading`, `onboarding`, `modality`, `settings`, `undo-and-redo`, `managing-notifications`, `privacy`. Others come from `python3 scripts/hig_page.py list`. Safari and browser behavior is not in the HIG; cite those findings as web platform behavior, not as a HIG page.

## Checklist before you finish

- Shell: `viewport-fit=cover`, zoom allowed, safe-area padding on every fixed element, `dvh` not `vh`.
- Structure: bottom tab bar when narrow, sidebar or top tabs when wide; tabs are links, actions live in the toolbar; one tinted primary action.
- Layers: content scrolls under floating bars; no opaque bar backgrounds; glass only on controls.
- Width: works from 320px to very wide with no horizontal scroll, no device sniffing; state survives a resize.
- Text: system font, `rem` sizes, 17px body on touch, fields at least 16px, layout intact at 200%.
- Color: variables by role; light, dark and high contrast all legible; state shown by more than color.
- Targets: 44px on touch with spacing; pressed and focus-visible states; hover guarded.
- Settings: reduced motion, reduced transparency, more contrast, dark all handled.
- Keyboard and assistive tech: logical tab order, labels on icon buttons, dialogs trap and return focus, Escape closes.
- Overlays: alerts are rare, specific and safe by default; sheets have Cancel; nothing stacks.
- Words: verb labels, helpful errors beside fields, no blame.
- Honesty: no Apple fonts, symbols, logos or imitation system dialogs; official SDK buttons for Sign in with Apple and Apple Pay.
