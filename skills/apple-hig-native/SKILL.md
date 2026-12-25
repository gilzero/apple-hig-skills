---
name: apple-hig-native
description: Apply Apple's current Human Interface Guidelines (2026 edition, Liquid Glass, iOS 27, iPhone Duo) when designing, building, adapting or reviewing native Apple apps for iPhone, iPhone Duo, iPad, Mac and Apple Watch. Use whenever the work touches how a SwiftUI, UIKit or AppKit app looks, is structured or behaves, such as choosing between tab bar, sidebar and split view, laying out a screen, toolbars, sheets, alerts, menus, search placement, Dynamic Type, Dark Mode, color, accessibility, widgets, Live Activities, complications, notifications, app icons, Sign in with Apple or Apple Pay buttons, or wording of labels and alerts. Also use for "make this feel native", "is this HIG compliant", "will App Review accept this UI", porting an iPhone app to iPad, Mac or Watch, supporting the foldable iPhone, and any Apple-platform UI review, even when the HIG is not mentioned. Not for web pages or web apps (use apple-hig-web), Android, or Flutter and React Native styling.
---

# Apple HIG for native apps

Apple's Human Interface Guidelines describe how apps on Apple platforms are expected to look and behave. This skill carries the September–October 2026 edition in condensed form, organized so you can design or review for iPhone, iPhone Duo, iPad, Mac and Apple Watch from one set of rules.

What you remember of the HIG from training is likely out of date. Since 2025 the guidelines have been rewritten around Liquid Glass, navigation bars were folded into toolbars, iPad gained free-form windows and a menu bar, iPhone Duo introduced side-mounted bars, Mac gained touch displays, and system color values changed. Prefer what is written here and in `references/` over memory, and when the two disagree or the stakes are high, read the live page.

## How to work

1. **Establish the brief.** Which platforms, what the app is for, and what kind of task this is: a new design, an adaptation to another platform, an implementation, or a review. If platforms are not stated, read the project (targets, deployment versions, existing UI) before assuming.
2. **Read the references that match.** Always `references/foundations.md` on first use in a session. Then the file for each target platform and for the components involved. The table below says which. For a review or a multi-platform design, read `foundations.md`, `navigation.md` and the platform files, and search (do not read in full) `components.md` and `patterns.md` for the controls and flows actually present. `mac.md` and `watch.md` open with the structural guidance; the detailed tables after it are for when you need a specific control or size.
3. **Decide structure before detail.** Pick the navigation model for each platform from `references/navigation.md`, then place the primary action, then lay out content. Most HIG problems are structural: the wrong container, actions in a tab bar, a modal where a pane belongs.
4. **Use system components and let them do the work.** Standard SwiftUI, UIKit and AppKit components already carry Liquid Glass, Dynamic Type, Dark Mode, pointer and focus behavior, right-to-left layout, reserved regions on iPhone Duo and accessibility. A custom control has to re-earn every one of those, so reach for one only when no system component fits, and say why.
5. **Check the result** against the checklist at the end of this file, and state what you could not verify (for example, behavior that needs a device or simulator).

When you give design advice, tie each decision to the rule behind it in a few words, and name the HIG page so the person can read further. When a request conflicts with the HIG, do what was asked if it is the user's product decision to make, and say plainly which guideline it departs from and what the risk is (confusion, App Review, accessibility). Some rules are enforced at review: Sign in with Apple and Apple Pay button artwork, In-App Purchase disclosure, permission pre-prompts, account deletion, Activity ring usage. Treat those as requirements.

## The rules that decide most cases

**Two layers.** Content fills the window edge to edge. Controls and navigation float above it in Liquid Glass. Do not put glass in the content layer, do not give bars opaque backgrounds, and let a scroll edge effect keep bar items legible. Extend backgrounds under sidebars and bars.

**Adapt to space, not to devices.** Lay out from size classes, container size, safe areas and layout margins. Never branch on device model, idiom or orientation, and never use fixed widths. iPhone Duo shows why: open, it is a regular-width display that still reports the phone idiom, so an idiom check gives it the wrong layout. Every app is resizable now: iPad windows, iPhone Mirroring, iPhone Duo, Mac. Function stays the same at every size; only how much is visible changes.

**Navigation.** Tab bars navigate and toolbars act; never mix them. iPhone: floating bottom tab bar, navigation stacks, sheets. iPad: top tab bar that can become a sidebar, split views. Mac: sidebar, split views, windows, and the menu bar containing every command. Watch: vertical pages or a shallow list. iPhone Duo: the system moves bars to the side; leave them there.

**One primary action.** One prominent, tinted control per view, on the trailing side of the toolbar or as the main button: the action that completes the view's task (Done, Send, Add in a sheet). An Add or Compose button in a list's toolbar stays untinted unless adding is the point of the screen. Everything else on glass stays monochrome. Destructive actions are never the default.

**Real controls.** Anything tappable is a `Button`, `Toggle`, `Link` or other control with a text label, even when only its icon shows. An `Image` with `onTapGesture` has no button trait, no pressed state, no keyboard or Voice Control access and usually no label.

**Sizes.**

| | iPhone, iPad | Mac | Watch |
|---|---|---|---|
| Body text (default / minimum) | 17 / 11 pt | 13 / 10 pt | 16 / 12 pt |
| Hit target (default / minimum) | 44 / 28 pt | 28 / 20 pt | 44 / 28 pt |
| Spacing around controls | about 12 pt with a bezel, about 24 pt without | same | same |

**Text.** Built-in text styles, never fixed point sizes, so Dynamic Type works. Layouts reflow at accessibility sizes instead of truncating. No Ultralight, Thin or Light weights.

**Color.** Semantic system colors by role. Custom colors need light, dark and increased-contrast variants. Contrast at least 4.5:1 for text (3:1 at 18 pt and up, or bold). Color is never the only signal. Follow the system appearance; no in-app light and dark switch.

**Respect settings.** Dynamic Type, Bold Text, Reduce Motion, Reduce Transparency, Increase Contrast, VoiceOver, Voice Control, Full Keyboard Access, Switch Control. Every gesture has a visible alternative.

**Modality.** Interrupt only with a reason. Alerts are for critical, actionable information, with verb buttons, at most three, and Cancel present for anything destructive. For delete: if it can be undone, do it and offer Undo with no confirmation; if not and the person chose Delete deliberately, confirm with an action sheet (`confirmationDialog`) that names the item; save alerts for loss the person did not expect. Sheets hold a scoped task and pair Done with Cancel; a view that saves as you edit is an inspector or a pushed screen, not a Done-and-Cancel sheet. One sheet at a time (an alert may appear over a sheet). Popovers only in regular width.

**Words.** Verb labels in title case ("Add to Cart"); alert buttons are the HIG's one exception, in sentence case, which only differs for labels of two or more words. Alert titles that say what happened, never "Error". No "Yes" and "No" buttons. Error text sits next to the problem and says how to fix it. "Tap" for touch and "click" for pointer.

**Ask late.** Permissions at the moment of use with a specific purpose string. Sign-in only when a feature needs it. Ratings only after real use. Nothing but the first screen at launch.

## Which reference to read

| Read | When |
|---|---|
| `references/foundations.md` | Always first: principles, layers, layout, Liquid Glass, color values, Dark Mode, type tables, motion, accessibility numbers |
| `references/navigation.md` | Structure of any app: tab bars, sidebars, split views, toolbars, search, sheets, scroll edge effects, buttons |
| `references/iphone-ipad.md` | Any iPhone or iPad work, iPad windows and menu bar, sharing one design across both |
| `references/iphone-duo.md` | The foldable: poses, reserved regions, arrangement views, vertical bars |
| `references/mac.md` | Mac apps, bringing an iOS design to the Mac, menu bar contents, Mac touch displays, Mac Catalyst, Mac-only controls |
| `references/watch.md` | Apple Watch: what the app should be, complications, Always On, Digital Crown, workouts |
| `references/components.md` | Any specific control: alerts, action sheets, menus, context menus, popovers, lists, text fields, toggles, pickers, segmented controls, progress, page controls, charts, keyboards |
| `references/patterns.md` | Flows and wording: launch, loading, onboarding, modality, settings, accounts, notifications permission, privacy, drag and drop, undo, files, ratings, writing, inclusion, right-to-left, branding |
| `references/inputs.md` | Gestures, standard keyboard shortcuts, pointer and focus behavior, Apple Pencil, Action button, Camera Control, game controls |
| `references/icons-and-images.md` | App icons (Icon Composer layers and the six appearances), interface icons, the standard symbol for each common action, SF Symbols rendering and animation, image scale factors |
| `references/system-experiences.md` | Widgets, Live Activities and Dynamic Island, notifications, Control Center controls, App Shortcuts, snippets, Siri, quick actions, App Clips, with size tables |
| `references/technologies.md` | Sign in with Apple, Apple Pay, In-App Purchase, generative AI features, machine learning, iCloud, Wallet, HealthKit, Maps, SharePlay, VoiceOver |
| `references/other-platforms.md` | Games, tvOS and visionOS in brief |

The references are condensed, and each section heading names its HIG page slug, ready to cite or to pass to the script. For anything they do not settle, read Apple's own text:

```bash
python3 scripts/hig_page.py list                  # all page slugs
python3 scripts/hig_page.py tab-bars sheets       # full current text of pages
python3 scripts/hig_page.py --changes toolbars    # what changed and when
python3 scripts/hig_page.py --grep "scroll edge"  # which pages mention a phrase
```

Use `--changes` when you suspect guidance has moved since this skill was written. The HIG is revised several times a year.

The HIG says what to build, not how. API names quoted in the references come from the HIG itself; before writing code against a new API (anything introduced with iOS 26 or 27), confirm its name and availability in the SDK, because the HIG does not give minimum versions. Searching the SDK's Swift interface is the quick way: `grep -rh -B3 "struct ArrangementView" "$(xcode-select -p)"/Platforms/iPhoneOS.platform/Developer/SDKs/iPhoneOS.sdk/System/Library/Frameworks/SwiftUI*.framework/Modules/*.swiftmodule/arm64e-apple-ios.swiftinterface` shows the declaration and its `@available` line. If these skills are installed, hand the implementation detail to them: `liquid-glass-modernization` for adopting Liquid Glass in an existing app, `app-resizability` for removing device and orientation assumptions, `swiftui-specialist` and `swiftui-whats-new-27` for SwiftUI APIs.

## Designing for several platforms at once

Design the information architecture once, then express it per platform. Do not design the iPhone app and stretch it.

1. List the app's sections, its object hierarchy and its three or four most frequent actions.
2. Map them with the structure table in `references/navigation.md`. The same sections become a bottom tab bar on iPhone, a top tab bar or sidebar on iPad, a sidebar on Mac. The same hierarchy becomes a stack, then two or three columns.
   - Settings: on the Mac it is always the Settings window from the App menu, never a tab or toolbar button (HIG: `settings`). The HIG gives no placement for iPhone and iPad; the working convention here is a tab only when people change settings often or the app has spare tabs, otherwise a toolbar or account button that opens a sheet. Leave out anything the system Settings app already controls.
   - A section with its own list and detail can hold a `NavigationSplitView` inside a `sidebarAdaptable` tab. On the Mac that makes three columns (sections, list, detail), which is the standard Mail-style layout; check it in a narrow window.
3. Give each platform what it alone expects. Mac: full menu bar, keyboard shortcuts, multiple windows, hover and context menus, settings window. iPad: resizable windows, pointer and keyboard, drag and drop, Pencil where relevant. iPhone: one-handed reach, widgets and Live Activities. iPhone Duo: nothing lost between displays, one more level of hierarchy when open. Watch: start from the complication and the notification, and cut the app down to seconds-long interactions.
4. Keep groupings, order, symbols and wording consistent across platforms so people who use several find things in the same relative place.
5. In SwiftUI prefer adaptive containers (`TabView` with `sidebarAdaptable`, `NavigationSplitView`, `ViewThatFits`, toolbar placements) over platform conditionals; use `#if os(...)` for the platform-only parts in step 3.

Present a multi-platform design as a short table of platform by navigation, primary action placement and platform-specific additions, followed by the code or the detailed layout.

## Reviewing an interface

Read the code or screenshots, then report findings in this form, most serious first:

```
## HIG review: <what was reviewed> (<platforms>)

<Verdict in one or two sentences, with the count per level>

### Must fix
1. **<Short problem>** — <where: file:line or screen>
   Guideline: <the rule in one sentence> (HIG: <page slug>)
   Fix: <the specific change>

### Should fix
...

### Consider
...

### Not verified
<what needs a device, simulator, or assets you were not given>
```

Must fix: breaks accessibility (unlabeled controls, tappable things that are not controls, text below the minimum, state by color alone), loses function at some size or setting, or risks App Review. Should fix: departs from platform convention in a way people will notice. Consider: polish.

One cause is one finding: list every place it shows up under it instead of repeating it. Report only what you can point to; do not pad the list with generic advice, and say so when a screen is fine.

Cite the HIG page by slug. The ones reviews use most: `layout`, `color`, `dark-mode`, `typography`, `materials`, `accessibility`, `motion`, `writing`, `tab-bars`, `toolbars`, `sidebars`, `split-views`, `search-fields`, `sheets`, `alerts`, `action-sheets`, `menus`, `popovers`, `buttons`, `lists-and-tables`, `text-fields`, `toggles`, `entering-data`, `feedback`, `loading`, `onboarding`, `modality`, `settings`, `undo-and-redo`, `managing-notifications`, `privacy`, `designing-for-ios`, `designing-for-iphone-duo`, `designing-for-ipados`, `designing-for-macos`, `designing-for-watchos`, `the-menu-bar`, `windows`, `ratings-and-reviews`, `sf-symbols`, `app-icons`. Others come from `python3 scripts/hig_page.py list`.

## Checklist before you finish

- Structure: right navigation container per platform; tabs navigate, toolbars act; one primary action, trailing and prominent.
- Layers: content reaches the edges and scrolls under bars; no custom bar backgrounds; no glass in content; standard Back and Close symbols.
- Adaptivity: works in compact and regular width, both orientations, a small iPad window, iPhone Duo open and closed; no device checks or fixed widths; safe areas respected.
- Text: text styles throughout; layout survives the largest accessibility size; nothing below the platform minimum.
- Color: semantic colors; light, dark and increased contrast all legible; meaning never by color alone; accent used sparingly.
- Targets: 44 pt on touch, 28 pt on Mac; spacing between adjacent controls.
- Accessibility: labels on every control and meaningful image; alternatives to gestures; Reduce Motion and Reduce Transparency honored.
- Modality: alerts only where warranted, with specific titles and verb buttons; sheets have Cancel; no stacked sheets.
- Mac: every command in the menu bar with standard shortcuts; windows resize and restore; settings in a Settings window.
- Watch: glanceable, shallow, usable in seconds; complication and notification designed, not just the app.
- Words: title-case verb labels, platform-correct terms, helpful errors.
- Permissions and sign-in requested at the point of need.
