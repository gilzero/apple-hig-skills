# Foundations

Condensed from Apple's Human Interface Guidelines (September–October 2026 edition). Numbers are in points. For full wording run `python3 scripts/hig_page.py <slug>` with `design-principles`, `layout`, `materials`, `color`, `dark-mode`, `typography`, `motion` or `accessibility`.

Contents: The eight principles · Two layers · Layout and adaptivity · Materials and Liquid Glass · Color · Dark Mode · Typography · Motion · Accessibility numbers

## The eight principles (HIG: `design-principles`)

The 2026 HIG opens with eight principles. Use them to settle trade-offs, and name the one you are applying when you explain a design decision.

| Principle | What it asks | A violation looks like |
|---|---|---|
| Purpose | Know what the app is for and make that great | A feature list with no clear main task |
| Agency | Let people act freely, stay informed, recover from mistakes | Forced flows, no undo, no way out of a modal |
| Responsibility | Be transparent, protect data | Permission asked at launch with no reason |
| Familiarity | Use known patterns, consistently | A custom back button that behaves differently per screen |
| Flexibility | Adapt to devices, inputs, abilities; keep context | Fixed layouts, touch-only actions, ignoring text size |
| Simplicity | Only what is necessary, clear hierarchy | Every action visible at once |
| Craft | Care about detail; stay current | Stale pre-Liquid Glass bars, misaligned radii |
| Delight | Know the feeling; don't decorate | Animation that slows a frequent action |

## Two layers (HIG: `materials`, `layout`)

Every screen has a content layer and a control layer. Content (lists, media, text, the app's background) fills the whole window. Controls and navigation (tab bars, toolbars, sidebars, sheets, menus) float above it in Liquid Glass. Most HIG rules about bars, color and materials follow from keeping these two layers distinct:

- Content extends under bars and sidebars to the window edge. Use a scroll edge effect, not an opaque bar background, to keep controls legible.
- Glass belongs to the control layer only. Structure inside the content layer uses standard materials and background colors.
- Brand color lives mostly in content, where it scrolls beneath the glass. Controls stay monochrome except the one primary action.

## Layout and adaptivity (HIG: `layout`)

- Decide layout from the space available (size classes, container size), never from device type or orientation. An iPhone app can be resized freely in iPhone Mirroring; an iPad or Mac window can be any shape; iPhone Duo changes size as it opens.
- Size classes on iOS and iPadOS: horizontal and vertical, each compact or regular. Consider every combination. A layout made only for compact portrait wastes a regular-width window; one made only for landscape iPhone (regular width, compact height) wastes height on iPad.
- Keep functionality identical across sizes. Change how much is visible, not what exists: tab bar becomes sidebar, overflow items become visible buttons.
- Lay out with safe areas, layout margins and layout guides. No fixed widths, no assumptions about a specific display.
- Reading order sets importance: most important content at the top and leading side. Align to aid scanning, indent to show subordination, group with space, shapes or separators.
- Use progressive disclosure (disclosure controls, menus, nested views) instead of showing everything.
- Full-screen background art extends under sidebars, toolbars and tab bars. If a sidebar or inspector would cover the important part of an image, use `backgroundExtensionEffect()` (UIKit `UIBackgroundExtensionView`), which mirrors and blurs the image under the adjacent component.
- When the aspect ratio changes, scale background artwork to fill; never stretch it, and avoid letterboxing.
- Support Dynamic Type in the layout: side-by-side views stack vertically, rows grow taller, single-line rows wrap to several lines, multicolumn text drops columns. Check `isAccessibilityCategory` style conditions for the largest sizes.
- Test the smallest and largest layouts first, then localizations and text sizes. Device Hub in Xcode previews devices, poses and resizing.
- macOS: nothing critical at the bottom edge of a window (people park windows half off-screen); keep content clear of the camera housing.
- watchOS: at most three glyph buttons or two text buttons side by side; prefer full-width buttons.

## Materials and Liquid Glass (HIG: `materials`)

- Liquid Glass is the material of the control layer on every platform. Standard components adopt it automatically. Do not put it in the content layer; the one exception is the transient interactive part of a control such as a slider thumb or toggle while it is being used.
- Apply glass to custom controls sparingly, only for the most important functional elements.
- Two variants. Regular blurs and adjusts luminosity for legibility; use it by default and whenever the component carries a lot of text (alerts, sidebars, popovers). Clear is highly translucent; use it only for controls floating over rich media such as photo and video.
- Clear glass over bright content needs a dark dimming layer at 35% opacity. Over dark content, or with AVKit playback controls, it does not.
- Glass has no color of its own. Small elements (toolbars, tab bars) flip between light and dark with the content behind them; large ones (sidebars) are more opaque.
- Inside the content layer use standard materials: ultra-thin, thin, regular (default), thick on iOS and iPadOS. Thicker gives text better contrast, thinner keeps more context. Pick by purpose, not by the color it happens to produce.
- On a material, use vibrant label and fill colors. Avoid quaternary labels on thin and ultra-thin.
- People can change how glass looks (system look preference, Reduce Transparency, Increase Contrast), so never depend on a particular translucency.
- watchOS: keep the default material background on full-screen modal sheets.

## Color (HIG: `color`)

- One meaning per color. If the accent color marks interactive elements, do not use it for static text.
- Every custom color needs four values: light, dark, and an increased-contrast version of each. Provide light and dark even in a single-appearance app, because glass adapts to both.
- Use dynamic system colors by role and never redefine a role (no separator color as text). Never hard-code their values; they change between releases.
- Never rely on color alone for state, interactivity or meaning. Add a shape, symbol or label.
- Color on glass: tint the background of the one primary action (the `.prominent` style does this with the accent color). Do not tint several controls. If the content is colorful, keep bars monochrome; if content is mostly monochrome, a brand accent color works well.
- Make the resting state of a screen (the top of a scroll view) legible; colorful content will pass under the bars only briefly.
- iOS background roles: `systemBackground` / `secondarySystemBackground` / `tertiarySystemBackground` for ordinary views, the `systemGrouped…` set for grouped tables. Primary for the view, secondary for groups within it, tertiary for groups within those.
- iOS foreground roles: `label`, `secondaryLabel`, `tertiaryLabel`, `quaternaryLabel`, `placeholderText`, `separator`, `opaqueSeparator`, `link`.
- macOS: use the AppKit roles (`labelColor`, `controlAccentColor`, `selectedContentBackgroundColor`, `windowBackgroundColor`, and so on). The person's accent color in System Settings replaces yours everywhere except fixed-color sidebar icons, so do not encode meaning in the accent color.
- Use Display P3 for wide color assets; check similar P3 colors on sRGB.
- watchOS: background color should carry information; avoid full-screen color on views that stay up for a long time.

Current system colors (light / dark / increased-contrast light / increased-contrast dark). Use the named API (`Color.red`, `.systemRed`); the values are for design work and for matching non-system surfaces.

| Color | Light | Dark | IC light | IC dark |
|---|---|---|---|---|
| Red | #FF383C | #FF4245 | #E9152D | #FF6165 |
| Orange | #FF8D28 | #FF9230 | #C55300 | #FFA056 |
| Yellow | #FFCC00 | #FFD600 | #A16A00 | #FEDF43 |
| Green | #34C759 | #30D158 | #008932 | #4AD968 |
| Mint | #00C8B3 | #00DAC3 | #008575 | #54DFCB |
| Teal | #00C3D0 | #00D2E0 | #008198 | #3BDDEC |
| Cyan | #00C0E8 | #3CD3FE | #007EAE | #6DD9FF |
| Blue | #0088FF | #0091FF | #1E6EF4 | #5CB8FF |
| Indigo | #6155F5 | #6D7CFF | #564ADE | #A7AAFF |
| Purple | #CB30E0 | #DB34F2 | #B02FC2 | #EA8DFF |
| Pink | #FF2D55 | #FF375F | #E7124D | #FF8AC4 |
| Brown | #AC7F5E | #B78A66 | #956D51 | #DBA679 |
| Gray | #8E8E93 | #8E8E93 | #6C6C70 | #AEAEB2 |
| Gray 2 | #AEAEB2 | #636366 | #8E8E93 | #7C7C80 |
| Gray 3 | #C7C7CC | #48484A | #AEAEB2 | #545456 |
| Gray 4 | #D1D1D6 | #3A3A3C | #BCBCC0 | #444446 |
| Gray 5 | #E5E5EA | #2C2C2E | #D8D8DC | #363638 |
| Gray 6 | #F2F2F7 | #1C1C1E | #EBEBF0 | #242426 |

## Dark Mode (HIG: `dark-mode`)

- Follow the system setting. Do not add an app-level appearance switch. A permanently dark interface is acceptable only for immersive media.
- Dark colors are not inversions. Use semantic colors, or Color Set assets with light and dark variants.
- Contrast: never below 4.5:1; aim for 7:1 for custom foreground and background pairs, especially small text. Test with Increase Contrast and Reduce Transparency, separately and together.
- iOS and iPadOS use base and elevated background sets: a layer in front (sheet, popover, a second window) is lighter. System background colors do this for you; custom backgrounds lose it.
- Soften pure-white image backgrounds so they do not glow. Provide separate light and dark icon art only when one does not work in both.
- macOS: give neutral-state custom component backgrounds some transparency so desktop tinting shows through; none in colored states.
- watchOS and visionOS have no Dark Mode setting.

## Typography (HIG: `typography`)

Default and minimum text size:

| Platform | Default | Minimum |
|---|---|---|
| iOS, iPadOS | 17 | 11 |
| macOS | 13 | 10 |
| watchOS | 16 | 12 |
| tvOS | 29 | 23 |
| visionOS | 17 | 12 |

- Use the built-in text styles so text scales with Dynamic Type. Avoid fixed point sizes.
- System fonts: SF Pro (iOS, iPadOS, macOS, tvOS, visionOS), SF Compact (watchOS), New York serif via `Font.Design.serif`, rounded variants via `.rounded`. Never embed the system fonts.
- Avoid Ultralight, Thin and Light weights. Prefer Regular, Medium, Semibold, Bold.
- Few typefaces. A custom font must support Dynamic Type and Bold Text; use larger sizes if it is thin.
- Build hierarchy with weight, size and color, and keep that hierarchy at every text size. Not everything needs to grow: tab titles and transient values can stay.
- At large sizes, minimize truncation, let labels wrap (`numberOfLines` 0), stack inline items under the text, scale meaningful icons (SF Symbols do this automatically).
- Leading: loose for wide columns and long passages, tight for height-constrained rows, never tight for three or more lines.
- macOS has no Dynamic Type; use the dynamic system font variants (`controlContentFont`, `labelFont`, `menuFont`, and so on) to match system controls.

Text styles at the default size (size/leading, weight; emphasized weight in parentheses):

| Style | iOS, iPadOS (Large) | macOS | watchOS (Large, 40–42 mm) |
|---|---|---|---|
| Large Title | 34/41 Regular (Bold) | 26/32 Regular (Bold) | 36/38.5 Regular (Bold) |
| Title 1 | 28/34 Regular (Bold) | 22/26 Regular (Bold) | 34/36.5 Regular (Semibold) |
| Title 2 | 22/28 Regular (Bold) | 17/22 Regular (Bold) | 28/30.5 Regular (Semibold) |
| Title 3 | 20/25 Regular (Semibold) | 15/20 Regular (Semibold) | 19/21.5 Regular (Semibold) |
| Headline | 17/22 Semibold | 13/16 Bold (Heavy) | 16/18.5 Semibold |
| Body | 17/22 Regular (Semibold) | 13/16 Regular (Semibold) | 16/18.5 Regular (Semibold) |
| Callout | 16/21 Regular (Semibold) | 12/15 Regular (Semibold) | — |
| Subhead | 15/20 Regular (Semibold) | 11/14 Regular (Semibold) | — |
| Footnote | 13/18 Regular (Semibold) | 10/13 Regular (Semibold) | 13/15.5 and 12/14.5 (Footnote 1, 2) |
| Caption 1 | 12/16 Regular (Semibold) | 10/13 Regular (Medium) | 15/17.5 Regular (Semibold) |
| Caption 2 | 11/13 Regular (Semibold) | 10/13 Medium (Semibold) | 14/16.5 Regular (Semibold) |

Dynamic Type range on iOS: Body runs from 14 (xSmall) to 23 (xxxLarge), then 28, 33, 40, 47, 53 at the five accessibility sizes (AX1–AX5). Large Title runs 31 to 40, then up to 60. Design for the layout at AX5, not just the default. The full tables, and tracking values for mockups, are on the `typography` page.

## Motion (HIG: `motion`)

- Motion must have a purpose: status, feedback, instruction. No motion for its own sake, and none on interactions people repeat often.
- Feedback motion is brief and precise, and follows the gesture's direction (what slides down dismisses by sliding up, not sideways).
- People can interrupt or cancel any animation; never make them wait for it.
- Motion is never the only carrier of information. Pair with haptics and sound.
- With Reduce Motion on: reduce automatic and repeated animation, tighten springs, track gestures directly, replace x/y/z transitions with fades, avoid animating depth and avoid animating into or out of blur.
- Liquid Glass motion is stronger under direct touch and subtler under a trackpad; standard components handle this.
- Games: hold a steady 30–60 fps by default on each platform.
- watchOS: layout and appearance animations have built-in easing that cannot be removed.

## Accessibility numbers (HIG: `accessibility`)

Control size (hit region, not necessarily the drawn shape):

| Platform | Default | Minimum |
|---|---|---|
| iOS, iPadOS | 44×44 | 28×28 |
| macOS | 28×28 | 20×20 |
| watchOS | 44×44 | 28×28 |
| tvOS | 66×66 | 56×56 |
| visionOS | 60×60 | 28×28 |

- Spacing: about 12 pt of padding around controls with a bezel, about 24 pt around controls without one.
- Contrast (WCAG AA, as Accessibility Inspector applies it): 4.5:1 for text up to 17 pt, 3:1 for text 18 pt and up, 3:1 for bold text at any size. If the default scheme misses these, it must meet them with Increase Contrast on. Check light and dark.
- Text must be enlargeable by at least 200% (140% on watchOS), through Dynamic Type or your own control.
- Every gesture has a visible alternative (a button for swipe-to-dismiss). Use the simplest gesture; no custom multi-finger gestures for frequent actions.
- Avoid controls that dismiss themselves on a timer. Prefer explicit dismissal.
- Audio information needs a text or visual equivalent (captions, subtitles, transcripts); audio cues pair with haptics.
- No autoplaying audio or video without visible controls. Honor Dim Flashing Lights.
- Label every element for VoiceOver and Voice Control; support Full Keyboard Access and Switch Control; do not override system shortcuts.
- Assistive Access (iOS, iPadOS): reduce to the core function, one step per screen, confirm twice before anything hard to undo.
- Audit with Accessibility Inspector; declare support through Accessibility Nutrition Labels in App Store Connect.
