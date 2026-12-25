# Component rules

Condensed from Apple's Human Interface Guidelines (September–October 2026 edition). The HIG is written for native apps; read each rule for its intent and apply it with web mechanics. Sizes in points equal CSS px. Mentions of Swift APIs are kept only as pointers to the native behavior being described. For full wording run `python3 scripts/hig_page.py <slug>`. Web markup for bars, sheets, alerts, menus and lists is in `layout-and-navigation.md`; this file is the fuller rule set per component.

Web equivalents: alert = `<dialog role="alertdialog">`; action sheet = bottom sheet of buttons (compact) or popover (regular); menu and context menu = `popover` with `role="menu"`; pop-up button = `<select>` or listbox; pull-down button = menu button; popover = `popover` attribute; text field = `<input>` with `type`, `inputmode`, `autocomplete`, `enterkeyhint`; toggle = `<input type="checkbox" role="switch">`; picker = `<select>`, `<input type="date">`; segmented control = radio group styled as segments, or `role="tablist"` when it switches views; slider = `<input type="range">`; progress = `<progress>` or `role="progressbar"`; disclosure = `<details>`.

Contents: Alerts · Action sheets · Menus · Context menus · Pop-up buttons · Pull-down buttons · Popovers · Lists and tables · Text fields · Toggles · Pickers · Segmented controls · Sliders · Progress indicators · Page controls · Disclosure controls

## Alerts (HIG: `alerts`)
- Use sparingly, only for critical, actionable information. Don't use for info only, for common undoable actions (even destructive ones), or at app launch. Do alert for uncommon, irreversible destructive actions.
- For choices tied to an intentional action, use an action sheet, not an alert.
- Content: title, optional informative text, **up to three buttons**. Text field allowed on iOS/iPadOS/macOS/visionOS, only if input is needed to resolve (secure field for passwords).
- Title: specific (what happened, context, why). Never "Error" or "Error 329347 occurred". No more than two lines. Full sentence = sentence case + punctuation; fragment = title case, no end punctuation.
- Informative text only if it adds value; short, complete sentences. Don't explain the buttons; if you must, say "choose" and name the button without quotes. Neutral, direct tone.
- Button titles: 1–2 words, verb preferred ("Erase", "Delete", "View All"), sentence-style capitalization, no end punctuation. Avoid "Yes"/"No". "OK" only in purely informational alerts. Cancel is always titled "Cancel".
- Placement: default button trailing in a row or top of a stack. Cancel leading in a row or bottom of a stack.
- Destructive style only for a destructive action the person didn't deliberately choose (not for "Empty Trash" confirming Empty Trash).
- Any destructive action requires a Cancel button. Don't make Cancel the default. To force reading, have no default button. A single default button is "Done", not "Cancel".
- Offer other cancel paths: exit to Home Screen (iOS/iPadOS); Esc or Command-Period (iOS/iPadOS/macOS/visionOS); Menu on tvOS remote.
- iOS/iPadOS: avoid scrolling alerts (short title, brief message).
- macOS: app icon shown automatically (replaceable); optional suppression checkbox, accessory view (`accessoryView`), Help button. Use `exclamationmark.triangle` sparingly (unexpected data loss); not for save or empty trash.
- visionOS: accessory view max height 154 pt, 16 pt corner radius.

## Action sheets (HIG: `action-sheets`)
- Use for choices related to an action the person initiated. Use sparingly. Not a menu (menus are deliberately revealed); not an alert.
- SwiftUI: confirmation dialog presentation modifier; UIKit: `UIAlertController.Style.actionSheet`.
- Title fits one line; message only if necessary.
- Destructive buttons use destructive style and go at the **top**. Cancel at the **bottom** (watchOS: upper-left corner). SwiftUI confirmation dialog includes Cancel by default.
- iOS/iPadOS: avoid scrolling.
- watchOS: **max four buttons including Cancel** (at most three others). Styles: Default, Destructive, Cancel.
- Not supported in visionOS.

## Menus (HIG: `menus`)
- Labels: verb/verb phrase for actions; **title-style capitalization**; drop articles (a, an, the).
- Append ellipsis (…) when more input or choices are needed before the action completes.
- Unavailable items dimmed (not hidden). A menu or submenu whose items are all unavailable must still open.
- Icons (updated July 2025 and June 2026): sparingly and purposefully (most common actions, key features, file locations, devices, visual concepts like rotate/flip, user content). Use standard system icons for common actions. No icon if none clearly fits. Within a group, **all items get icons or none do**.
- Order: important/frequent first; group related items with separators; keep related commands together even if rarely used. Long menus: split or use submenu; long is fine for user/dynamic content (History, Bookmarks).
- Submenus: use sparingly (e.g. when a term repeats in more than two items: "Sort by" > Date, Score, Time); **one level**; more than about five items suggests a new menu. Prefer submenu to indentation.
- Toggled items: changeable label (Show Map / Hide Map); add a verb if ambiguous (Turn HDR On, not HDR On); or show both items; or checkmark for active attributes. Consider a "Plain"-style reset for multiple toggles.
- iOS/iPadOS layouts (`preferredElementSize`): Small = row of 4 icon-only items on top (only closely related sets like Bold/Italic/Underline/Strikethrough); Medium = row of 3 icon+short label (three frequent actions); Large (default) = list.
- visionOS: small or large only; open near the controlled content; prefer `subtle` breakthrough effect over `prominent`/`none` (Dec 2025).
- In-game menus: use platform default interaction; ensure legible, tappable size.

## Context menus (HIG: `context-menus`)
- Quick access to the most relevant commands for an item; not advanced/rare ones. Keep short. Support consistently across the app.
- **Every item must also be available in the main UI** (macOS: menu bar).
- Submenus: one level, descriptive title. Separators: no more than about **three groups**.
- **Hide unavailable items, don't dim** (macOS exception: Cut, Copy, Paste may be dimmed).
- Most frequent items nearest the finger/pointer; may need reversed order when menu opens above.
- Don't show keyboard shortcuts in context menus.
- Title only if it clarifies the effect (e.g. number of selected messages). Use system icons for Copy, Share, Delete.
- iOS/iPadOS/visionOS: destructive items **at the end**, marked destructive (red).
- iOS/iPadOS: provide a context menu **or** an edit menu for an item, not both. Prefer a graphical preview; match its clipping path to its shape (`UIContextMenuInteractionDelegate`). iPadOS: consider context menu on empty area to create new objects.
- Reveal: touch/pinch and hold (iOS/iPadOS/visionOS); Control-click (macOS/iPadOS); secondary click.
- visionOS: consider instead of panel/inspector; don't exceed window height.
- Not supported in watchOS.

## Pop-up buttons (HIG: `pop-up-buttons`)
- Flat list of **mutually exclusive** options or states. Use a pull-down button instead for actions, multiple selection, or submenus.
- Provide a useful default (the most likely). Make options predictable (introductory label or descriptive button label). Optional "Custom" item and explanatory text below the list.
- iPadOS: in popovers/modals, consider instead of a disclosure-indicator drill-in for small option sets.
- Not supported in tvOS or watchOS.

## Pull-down buttons (HIG: `pull-down-buttons`)
- Commands/items directly related to the button (Add, Sort, Back history). Mutually exclusive non-command choices: pop-up button.
- Don't hide all of a view's primary actions in one.
- **Minimum three items**; for 1–2 use buttons or toggles. Avoid very long lists.
- Menu title only if it adds meaning. Icons only when they add value (SF Symbols).
- Destructive items shown in red; **confirm** with an action sheet (iOS) or popover (iPadOS).
- iOS/iPadOS: a "More" (ellipsis) button saves space but hurts discoverability. Can also open on touch and hold.
- Not supported in tvOS or watchOS.

## Popovers (HIG: `popovers`)
- Transient; a small amount of information or a few related tasks. Never for warnings (use an alert).
- Arrow points at the source; don't cover the source or essential content.
- Close/Cancel/Done button only for confirmation or guidance (save vs discard). Otherwise dismiss on outside tap or selection; stay open for multiple selection.
- Auto-dismissal of a nonmodal popover **must save work**; discard only on explicit Cancel.
- One at a time; never cascade popovers; nothing on top of a popover except an alert. Let one tap close one and open another.
- Not too big; animate size changes. Don't write "popover" in help text.
- iOS/iPadOS: **avoid popovers in compact views**; use a full-screen modal such as a sheet. Adapt by size class.
- macOS: may be detachable into a panel; change appearance minimally.
- Not supported in tvOS or watchOS.

## Lists and tables (HIG: `lists-and-tables`)
- Best for text. Widely varying item sizes or many images: collection. Hierarchy on macOS: outline view.
- Allow reordering where useful. iOS/iPadOS require edit mode to select table items.
- Selection feedback: navigation lists keep the row highlighted; option lists highlight briefly then show a checkmark.
- Succinct row text; long content goes in a detail view. Consider middle truncation.
- Multicolumn headings: nouns, title case, no end punctuation. No heading in single column: add a label or header.
- Styles via `ListStyle` (iOS grouped; macOS bordered with alternating rows; watchOS elliptical). Rows: `UIListContentConfiguration`.
- iOS/iPadOS/visionOS: info (detail disclosure) button reveals info about a row only, never navigation; drill-in uses a disclosure indicator. **Don't add an index to tables with trailing controls.**
- macOS: click heading to sort, again to reverse; resizable columns; consider alternating row colors.
- tvOS: focused rows grow and round; don't add your own corner masks to images.
- watchOS: limit rows (offer "view more"); keep detail views non-scrolling to support vertical page-based navigation.

## Text fields (HIG: `text-fields`)
- Small, specific input; larger text: text view.
- Placeholder hint **plus** a separate label (placeholder disappears).
- **Always use a secure field (`SecureField`) for sensitive data.**
- Size the field to expected input; stack vertically, consistent widths, even spacing; logical tab order.
- Validation timing: email on leaving the field; username/password before leaving.
- Use number formatters; don't assume locale formatting.
- Overflow clips by default; wrap or truncate as needed; expansion tooltip for clipped text.
- iOS/iPadOS/tvOS/visionOS: set the matching keyboard type.
- iOS/iPadOS: Clear button at trailing end; leading image indicates purpose, trailing for extra features.
- macOS: text + choice list = combo box.
- tvOS/watchOS: minimize text entry; watchOS prefer lists.

## Toggles (HIG: `toggles`)
- Only two opposing states; a list of choices: pop-up button.
- Make state differences obvious; **never color alone**.
- iOS/iPadOS: **switch style only in a list row** (no extra label). Outside lists use a toggle button (icon plus background change; no explanatory label; `changesSelectionAsPrimaryAction`). Default green switch; change only if needed, keeping contrast.
- macOS: switch, checkbox, radio buttons in window body only, **never toolbar or status bar**.
  - Switch for emphasized/group settings; mini switch for grouped-form rows (regular for parent, mini for children). Don't replace existing checkboxes with switches.
  - Checkbox: title on trailing side; on/off/mixed (dash, `allowsMixedState`); use for hierarchies with leading alignment and indentation; parent shows mixed when children differ. Group label baseline aligned with first checkbox.
  - Radio: mutually exclusive, typically **2–5**; more than about five: pop-up button. Multiple selection: checkboxes. Single on/off: checkbox. Consistent horizontal spacing based on longest label.

## Pickers (HIG: `pickers`)
- Medium-to-long lists. Short list: pull-down button. Very large: list/table (with index).
- Predictable, logical order (e.g. alphabetical). Show in context (below/near the field, bottom of window, or popover); don't switch views.
- Minute interval must divide evenly into 60 (default 0–59).
- iOS/iPadOS date picker styles: Compact, Inline, Wheels, Automatic. Modes: Date, Time, Date and time, Countdown timer (**max 23 h 59 min**; not available in inline or compact). Compact when space is tight; it opens a modal; tap outside confirms.
- macOS: textual (compact, specific entry) or graphical (calendar browsing, ranges, clock). `NSDatePicker`.
- watchOS: Digital Crown, wheels style; long lists use `navigationLink` style.

## Segmented controls (HIG: `segmented-controls`)
- 2+ equal-width segments; single choice (macOS also multiple), or momentary action buttons.
- Don't mix selection and actions in one control.
- Max about **5–7 segments** wide, about **5 on iPhone**.
- Text or images, not both; similar content size; nouns/noun phrases in title case; no introductory text needed with text labels.
- iOS/iPadOS: switch closely related subviews; separate app sections use a tab bar.
- macOS: main-window view switching uses a tab view; segmented controls in toolbar/inspector. Tooltips per segment; introductory text/labels for symbols; consider spring loading.
- tvOS: prefer split view for filtering; segments select on focus, keep other focusables away.
- Not supported in watchOS.

## Sliders (HIG: `sliders`)
- Minimum leading (or bottom), maximum trailing (or top).
- Wide ranges: add text field and stepper.
- iOS/iPadOS: **don't use a slider for audio volume**; use a volume view.
- macOS: tick marks optional; linear for fixed range, circular for repeating/continuous (rotation 0–360; spins to 1440). Live feedback. Introductory label: sentence case ending with colon. Label at least min and max ticks; tooltip showing value.
- visionOS: prefer horizontal. watchOS: stepped or continuous with +/- buttons; custom glyphs if needed.
- Not supported in tvOS.

## Progress indicators (HIG: `progress-indicators`)
- Prefer determinate. Report accurately; even pacing (avoid 90% fast then slow last 10%). Keep moving; explain stalls.
- Switch indeterminate to determinate when duration is known. **Don't switch from circular to bar.**
- Bars fill leading to trailing; circular fill clockwise. `ProgressView`.
- Optional description: specific; avoid "loading", "authenticating". Consistent location.
- Offer Cancel; add Pause if cancel loses work; alert to confirm cancel when progress would be lost.
- iOS/iPadOS refresh control (`UIRefreshControl`): pull to refresh, but still auto-update. Title only if informative (e.g. last update), never "pull to refresh" instructions.
- macOS: indeterminate bar or spinner; spinner for background or tight spaces; don't label spinners.
- watchOS: white by default; tint allowed.

## Page controls (HIG: `page-controls`)
- Ordered flat list of peer pages; not hierarchy (use sidebar/split view). **Center at bottom.**
- Avoid more than about **10 dots** (use a grid).
- No more than **two different indicator images**; simple (no text, negative space, inner lines); don't color indicators.
- iOS/iPadOS: tap leading/trailing of current dot or scrub. **No animated page transitions during scrubbing** (animate only taps). `backgroundStyle`: Automatic (on interaction; non-primary navigation), Prominent (primary navigation only), Minimal (position only; don't support scrubbing). APIs: `preferredIndicatorImage`, `setIndicatorImage(_:forPage:)`, `UIPageControl.InteractionState`.
- tvOS: full-screen page collections only. visionOS: display only, not interactive.
- watchOS: bottom (horizontal) or beside Digital Crown (vertical tab view); prefer vertical pagination; ideally one screen per page, variable-height pages after fixed ones.
- Not supported in macOS.

## Disclosure controls (HIG: `disclosure-controls`)
- Frequent controls visible; advanced hidden by default.
- Triangle: points inward from leading edge when closed, down when open; descriptive label ("Advanced Options").
- Disclosure button: points down when closed, up when open; near what it reveals; **max one per view**.
- iOS/iPadOS/visionOS: SwiftUI `DisclosureGroup`. Not supported in tvOS or watchOS.
