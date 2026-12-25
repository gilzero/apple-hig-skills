# Navigation: tab bars, sidebars, toolbars, search, split views, sheets, scrolling

Condensed from Apple's Human Interface Guidelines (September–October 2026 edition). For full wording run `python3 scripts/hig_page.py <slug>` with `tab-bars`, `sidebars`, `toolbars`, `search-fields`, `split-views`, `sheets`, `scroll-views` or `buttons`.

Contents: Choosing the structure · Tab bars · Sidebars · Split views · Toolbars · Search · Sheets · Scroll views and scroll edge effects · Buttons

## Choosing the structure

| App shape | iPhone | iPad | Mac | Watch |
|---|---|---|---|---|
| A few peer sections | Tab bar (bottom, floating) | Tab bar (top), optionally `sidebarAdaptable` | Sidebar, or tabs listed in the View menu | Vertical `TabView` pages or a list |
| Many sections or user collections | Tab bar with the main few; the rest reachable from within | `sidebarAdaptable` tab view | Sidebar | Keep it shallow; cut sections |
| Hierarchy (list, then detail) | Navigation stack | `NavigationSplitView`, two or three columns | `NavigationSplitView` | List, then detail; detail pages in a vertical tab view |
| Document or canvas | Full screen with toolbar | Toolbar with customization, inspector | Window per document, toolbar, menu bar commands | Not suited |
| One focused task | Single view, toolbar actions | Same, centered content | Single window | Single screen |

Tabs are for navigation, toolbars for actions on the current view, and they are never swapped. A sidebar needs space; where space is short, a tab bar is the better navigation control, and `sidebarAdaptable` gives both.

## Tab bars (HIG: `tab-bars`)

- Navigation only. Never put an action (compose, add) in a tab bar; that belongs in a toolbar.
- Keep the tab bar visible throughout the app. Hide it only under a modal.
- Never disable or hide a tab. If a section is empty, explain why inside it.
- Use as few tabs as the app needs, and avoid the More overflow tab. On iPad with customization, default to five or fewer so compact and regular sizes match.
- Each tab has a label, a single word where possible, and a filled SF Symbol.
- Badges (red oval, white number or exclamation mark) only for critical information.
- If content is colorful, keep the tab bar monochrome or choose a clearly distinct accent.
- iOS: floats at the bottom on Liquid Glass. With an accessory (a mini player), the bar can minimize on scroll and restore on tap or scroll to top: `TabBarMinimizeBehavior`, `UITabBarController.MinimizeBehavior`. A search tab sits at the trailing end.
- iPadOS: sits near the top. `tabBarOnly` is fixed; `sidebarAdaptable` adds a button to turn it into a sidebar. Prefer the tab bar and offer the sidebar for complex apps. Let people customize with `TabViewCustomization` or `UITab.Placement`. A tab bar and toolbar can share the top row.
- iPhone Duo: the tab bar moves to the side on the outer display and on the inner display in landscape. See `iphone-duo.md`.
- macOS: top-level navigation is a sidebar; a `sidebarAdaptable` tab view presents as one. watchOS: not supported.

## Sidebars (HIG: `sidebars`)

- Leading side; navigates between areas or top-level collections. On iOS and iPadOS consider a tab bar first.
- At most two levels of hierarchy. Deeper than that, add a content list column between the sidebar and the detail.
- Group long sidebars with disclosure controls; title groups with short labels.
- Let people customize what is in the sidebar and hide it by the platform's usual means: edge swipe on iPad, a toolbar button and View > Show Sidebar / Hide Sidebar on Mac. Do not hide it by default.
- Sidebars float in the glass layer. Extend rich content beneath them by horizontal scrolling or `backgroundExtensionEffect()`.
- Icons are SF Symbols in the accent color. On Mac the person's system accent color applies, so use a fixed color only when it carries meaning (Mail's yellow VIP).
- Sidebar only, with no tab bar option: `NavigationSplitView` or `UISplitViewController`. In UIKit lists use `UICollectionLayoutListConfiguration.Appearance.sidebar`.
- macOS: row height follows the system sidebar icon size setting (small, medium, large). Collapse the sidebar automatically as the window narrows. Nothing critical at the bottom of the sidebar.
- watchOS: not supported.

## Split views (HIG: `split-views`)

- Keep the current selection highlighted in every pane that leads to the detail.
- Use in regular width. In compact width a split view collapses to a single column stack.
- iPadOS: two or three columns. Design for narrow, compact and intermediate window widths, and make sure every pane stays reachable.
- macOS: panes can split vertically, horizontally or both; set minimum and maximum sizes so the divider never vanishes; prefer the thin 1 pt divider; let people hide panes and give more than one way to bring them back (toolbar button plus menu command with a shortcut).
- watchOS: shows either list or detail full screen. Open on the most relevant detail; put multiple detail pages in a vertical tab view.
- Support drag and drop between panes.

## Toolbars (HIG: `toolbars`)

A toolbar holds the view's title, navigation controls (back, sidebar toggle, search) and actions. On iOS the top toolbar is what used to be called the navigation bar.

Placement:
- Leading edge: back, sidebar toggle, then the title, then an optional document menu (Duplicate, Rename, Move, Export). Not customizable.
- Center: common controls, or the title. On iPad and Mac this is the customizable region and collapses into the system overflow menu as the window narrows.
- Trailing edge: items that must stay available, inspector buttons, search, the More menu, and the one primary action. Always visible.

Rules:
- Do not overcrowd. Aim for at most three groups. Decide which items overflow first.
- Never build your own overflow menu; the system adds one on iPad and Mac (and iPhone Duo). Avoid layouts that overflow by default. A More menu holds lesser actions, and only when needed.
- Use `ToolbarItemGroup` or `UIBarButtonItemGroup` to group. Do not add manual spacing, except fixed space between adjacent text buttons so they do not read as one label.
- Prefer SF Symbols without enclosing borders; the glass section is the container. Use text only where no symbol reads well (Edit). Give every item both a title and a symbol so the system can choose and can label the overflow menu.
- Back and Close use the standard symbols, never the words "Back" or "Close".
- One primary action, on the trailing side, in the `.prominent` style (Done, Submit, Send). It is the only tinted control.
- Do not give toolbars a custom background or tint the controls. Let content show through and use `ScrollEdgeEffectStyle` if legibility needs help.
- Custom controls in a bar need a corner radius concentric with the bar.
- Title: a word or short phrase under about 15 characters, never the app name. Leave it empty when the content makes it obvious.
- iOS: only the essential items; use a large title that collapses on scroll (`prefersLargeTitles`).
- macOS: every toolbar item is also a menu bar command. Let people customize the toolbar.
- watchOS: buttons at `topBarLeading`, `topBarTrailing`, `bottomBar`; or a scrolling button revealed at the top with `primaryAction` for an important action that is not the view's main purpose.
- Hiding bars for immersion is fine when contextual and reliably reversible.

## Search (HIG: `search-fields`, `searching`)

- Placeholder text states what can be searched. Search as people type. Show recents and suggestions. Most relevant results first, grouped by category. Default to the broad scope and let people narrow with a scope bar or tokens.
- iOS, three placements:
  - A tab at the trailing end of the tab bar. Standard style opens a landing page with suggestions and categories (TV, Music). Button style focuses the field and raises the keyboard immediately and returns to the previous tab afterward.
  - In a toolbar. Put it at the bottom when there is room (Settings, Mail, Notes); at the top when the bottom must stay clear or has no toolbar (Wallet).
  - Inline above the list it filters, when search is local to that view; consider pinning it under the top toolbar.
- iPadOS and macOS: trailing side of the toolbar for general search, especially with split views; top of the sidebar when filtering the sidebar; a sidebar or tab item when search is a discovery area. Focus the field on arrival in a dedicated search area, except on iPad with only the on-screen keyboard. In compact width, move search above the content list column.
- watchOS: tapping the field opens full-screen text input.
- One obvious place for app-wide search; let people clear history.

## Sheets (HIG: `sheets`)

- For a scoped task tied to the current context. Long or complex flows belong in a full-screen modal (iOS, iPadOS) or a new window (macOS).
- One sheet at a time. If a sheet leads to another, close the first.
- Buttons: Cancel or Close dismisses without saving; Done saves and dismisses; Back steps within a flow and never dismisses. Done always comes with Cancel or Back. Never show all three together.
- iOS and iPadOS: Cancel on the leading edge of the sheet's top toolbar, Done on the trailing edge.
- Detents: large is automatic; add medium for progressive disclosure on iPhone; custom detents allowed. Show the grabber on resizable sheets (`prefersGrabberVisible`).
- Support swipe down to dismiss. If there are unsaved changes, confirm with an action sheet.
- Nonmodal sheets (iOS, iPadOS) let people keep working in the parent view, like a formatting palette.
- iPadOS: use page or form sheet styles.
- macOS: always modal to its window, but other windows stay usable. Pick a sensible default size. For repeated input and observation use a panel.
- watchOS: full-screen, brief and occasional, never for navigation. Keep the default dismiss control or use a symbol.

## Scroll views and scroll edge effects (HIG: `scroll-views`)

- A scroll edge effect separates floating bars from the content scrolling behind them. It replaces opaque bar backgrounds.
- Prefer the automatic style. Hard and soft styles exist for custom bars; test soft for legibility.
- Use it only where a scroll view sits behind floating elements. One effect per view; in split views give each pane its own at a consistent height.
- APIs: `ScrollEdgeEffectStyle`, `UIScrollEdgeEffect.Style`, `NSScrollEdgeEffectStyle`. Custom bars above content: `safeAreaBar` keeps the effect and the insets.
- Show that content scrolls by letting a partial item peek at the edge.
- Never nest scroll views of the same axis.
- Paged scrolling: show a page control and hide the scroll indicator on that axis.
- watchOS: prefer vertical scrolling with the Digital Crown; use vertical tab views for pages, one screen per page where possible.

## Buttons (HIG: `buttons`)

- Hit region at least 44×44 pt (60×60 on visionOS, 28×28 on Mac). Custom buttons need a press state.
- One or two prominent buttons per view at most. Distinguish the preferred choice by style, never by size.
- Roles: normal, primary (responds to Return, uses the accent color), cancel, destructive (system red). Never give a destructive action the primary role.
- Labels: a verb, title case ("Add to Cart"). Familiar SF Symbols for familiar actions.
- iOS and iPadOS: show an activity indicator inside the button for slow actions, with an in-progress label ("Checking out…").
- macOS: an ellipsis on a push button that opens another window or view; one help button per window; square and image buttons belong in the view, never the toolbar.
- watchOS: full-width capsule buttons for primary actions; corner buttons through the toolbar; same height when two share a row.
