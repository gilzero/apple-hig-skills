# iPhone Duo

iPhone Duo is the folding iPhone introduced with iOS 27: an outer display used closed, an inner display used open, and a center hinge. Condensed from the HIG page "Designing for iPhone Duo" (new September 9, 2026). Full text: `python3 scripts/hig_page.py designing-for-iphone-duo`. Only this page carries Duo guidance; component pages do not mention it yet, so check it for updates before a Duo-specific design.

It is still an iPhone. Everything in the iOS guidance applies. An app built from standard components that already resizes adapts to every pose with little work.

## What is different (HIG: `designing-for-iphone-duo`)

| | Outer display (closed) | Inner display (open) |
|---|---|---|
| Width class | Compact | Regular |
| Shape | Wider and shorter than other iPhones | Large, near square, divided by the fold when partly open |
| Bars | Toolbar, tab bar, navigation controls, status bar and Dynamic Island on the side (vertical) | On the side in landscape; standard horizontal bars in portrait |
| Camera | In the corner, always visible, in line with the side controls | Under the display, hidden until active |

Poses: closed, fully open, partly folded like a book, set down on a surface, standing on its edges. Do not design a layout per pose. A compact-width layout and a regular-width layout, driven by size classes, cover all of them.

## Rules (HIG: `designing-for-iphone-duo`)

Resizing
- Build to resize. Between two displays, the poses and Split View multitasking, the app appears at many sizes. Use size classes, layout margins and safe area insets. No fixed widths, no display-specific checks.
- Do not reinvent the app when it grows. Let the existing layout expand, and show one more level of hierarchy on the inner display where it helps: Mail shows the list or a message when closed, and both side by side when open.
- Same functionality and same state on both displays and in every pose. Controls may overflow and content may move, but nothing disappears.
- Avoid large layout changes as the device folds. Move only what must move to stay visible and tappable.

Reserved regions
- Besides safe areas, three reserved regions shape the space: the outer camera (always present; expands into the Dynamic Island for Live Activities), the inner camera (only while active; UI moves aside), and the folding region (only when partly open; it splits the inner display into two usable areas).
- Alerts, context menus and sheets move clear of the fold automatically. Split views adjust column widths and margins to the inner display's symmetry.
- For custom components use `ReservedRegion` (SwiftUI) or `UIView.ReservedRegion` (UIKit) to keep important elements out of the center.
- In a grid, prefer an even number of columns so content divides cleanly at the fold.

Containers
- `NavigationSplitView` / `UISplitViewController`: expanded on the inner display, collapsed to one pane on the outer.
- `ArrangementView` (SwiftUI) / `UIArrangementViewController` (UIKit) holds a primary and a secondary view and arranges them by size, orientation and reserved regions. In the Xcode 27.3 SDK (checked December 2026) `ArrangementView`, `ReservedRegion` and `ToolbarVerticalCompressionBehavior` are available from OS 27.1, not 27.0, while `ToolbarItemVisibilityPriority` and `ToolbarOverflowMenu` are in 27.0. Set the deployment target or an availability fallback to match.
- The inner display is regular width but the device idiom is still phone. Code that picks a layout from `userInterfaceIdiom` gives the open Duo the compact iPhone layout, or hides iPad-only features from it; size classes get it right.
  - Split arrangement: side by side when wider than tall, stacked when taller than wide. Use where you would have written an `HStack` or `VStack` of two panes. You can limit the axes.
  - Overlay arrangement: primary over secondary; when partly folded each takes a side. Use where you would have written a `ZStack`. The secondary can be collapsed.
  - It does layout only. Keep navigation containers (split views, tab views) outside it.

Vertical controls
- Do not override the side placement of bars. It is the defining pattern of the device, and standard components provide it.
- Content space is asymmetric because controls sit on one edge. Rely on safe areas, including for controls on the opposite edge when two apps share the inner display (each app puts controls on its outer edge).
- Side controls stay aligned with the hardware, so they stay on the same side in right-to-left languages.
- Order on the vertical axis: primary navigation (Back, Close) at the top, then prominent actions (Done), then the remaining items in their original groups. The system separates top-bar items from bottom-bar items.
- Items overflow from bottom to top. Set `ToolbarItemVisibilityPriority` (UIKit `UIBarButtonItemVisibilityPriority`), first on groups and then on items, so frequent actions (Compose, New Note) and items with badges stay visible longest.
- Group with `ToolbarItemGroup` / `UIBarButtonItemGroup`; never space manually.
- Every non-text item needs a title and a symbol (`Label`). Titles are used in overflow menus and expanded forms.
- Keep text-only buttons to a minimum: items with text stay in a horizontal bar.
- When space runs out, choose what to keep with `ToolbarVerticalCompressionBehavior` (UIKit `UIVerticalBarCompressionBehavior`). Navigation-focused views keep the tab bar and overflow the toolbar, which is the default. Task-focused views minimize the tab bar and keep the toolbar actions.
- Use the system overflow menu: `ToolbarOverflowMenu` (UIKit `additionalOverflowItems`). Move any custom overflow into it. The ellipsis symbol is reserved for overflow; give other menus a different symbol.
- Keep controls next to the content they affect. In Mail, list controls stay above the list pane instead of moving to the side.
- Keep the relative positions of controls as similar as possible across poses.
- Views that need no bars can span the full width (Calculator), as long as nothing collides with the Dynamic Island or status bar. A background or header can span the full width while scrolling content stays inset.

Games
- Playable in every pose. Locking to portrait or landscape is allowed, but fill the screen as the pose changes.
- Keep text and control sizes steady while resizing. Change aspect ratio in preference to letterboxing; if bars are unavoidable, fill them with artwork.

## Checking a design

1. Outer display: is everything reachable in a compact width with bars on the side, and does the title still fit?
2. Inner display, landscape and portrait: does the layout gain a column or a level of hierarchy without rearranging what was already there?
3. Partly folded: is anything important sitting on the fold?
4. Opening and closing mid-task: is scroll position, selection and input preserved?
5. Split View on the inner display with controls on the opposite edge.
6. Toolbar at its tightest: which items overflowed, and are the right ones still visible?

Preview poses with Device Hub in Xcode. For implementation, use the `app-resizability` skill if it is available; it covers replacing screen-, idiom- and orientation-based code.
