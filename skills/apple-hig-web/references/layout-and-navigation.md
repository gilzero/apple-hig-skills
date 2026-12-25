# Layout and navigation on the web

How the HIG's structure rules translate to HTML and CSS. The rules are Apple's (2026 edition); the web mechanics are this skill's translation, written in plain CSS so they drop into any framework. Tokens such as `--hig-hit` come from `assets/hig.css`. For current browser API details defer to up-to-date web references.

Contents: Page shell · Size classes as width queries · Tab bar · Sidebar and split view · Toolbar · Scroll edge effect · Search · Sheets · Alerts and confirmation · Menus and popovers · Buttons · Lists

## Page shell (HIG: `layout`)

```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
```

- `viewport-fit=cover` lets content reach the display edges; from then on you must pad with the safe area yourself. Never add `user-scalable=no` or `maximum-scale=1`: people need pinch zoom, and text must be enlargeable to 200%.
- Content fills the viewport and scrolls under the floating bars. Bars are `position: fixed` or `sticky` and inset by the safe area; the scrolling content gets matching padding so the first and last items can come fully into view.

```css
.app { min-height: 100dvh; background: var(--hig-bg); }
.content {
  padding-top: calc(var(--bar-top, 0px) + var(--hig-safe-top));
  padding-bottom: calc(var(--bar-bottom, 0px) + var(--hig-safe-bottom));
  padding-inline: max(var(--hig-margin), var(--hig-safe-left)) max(var(--hig-margin), var(--hig-safe-right));
}
```

- Use `dvh`, not `vh`, so the layout follows the browser chrome as it collapses. Pin bottom controls with the safe area, and keep them above the on-screen keyboard (see `apple-on-the-web.md`).
- Constrain reading width (about 60–75 characters) and center it; do not stretch a single column across a wide window. Use the extra width for another column.

## Size classes as width queries (HIG: `layout`)

The HIG's rule is to lay out from the space available, not from the device. On the web that means width queries, and never user-agent sniffing. A window on a Mac can be phone-narrow; a phone in landscape or a foldable can be wide.

```css
/* compact width (default): one column, bottom tab bar, sheets */
@media (width >= 48em) {
  /* regular width: sidebar or top tabs, split view, popovers */
}
@media (width >= 72em) {
  /* room for a third column or an inspector */
}
```

- Use media queries for the app shell (bars, sidebar, sheets) and container queries for components inside it (a card grid, a list row that stacks). Do not make the element that contains the fixed bars a query container: containment can turn it into the containing block for `position: fixed` children, and the bars then scroll with the page.
- The breakpoints are this skill's convention, not Apple numbers; move them to where the content needs them. Using `em` means a reader with large text gets the compact layout sooner, which is the same reflow the HIG asks for with Dynamic Type.
- Separate questions get separate queries: width decides layout; `(pointer: coarse)` decides target size; `(hover: hover)` decides whether hover reveals anything. A touch laptop and an iPad with a trackpad are both and neither.
- Keep function identical at every width. Change what is visible, not what exists.
- Width changes while the page is open (rotation, window resize, a foldable opening). Keep scroll position, selection and typed input across the change.

Routing: every screen is a URL (History API, or hash routes in a single file). The in-page Back control calls the same navigation as the browser's back button when there is history, and goes to the parent screen when the page was opened by a deep link. After deleting the item being shown, replace the URL with the parent's so Back does not return to a dead page. On a route change move focus to the new screen's heading.

## Tab bar (HIG: `tab-bars`)

Top-level navigation between a few peer sections. Compact width: floating at the bottom. Regular width: at the top, or converted to a sidebar.

```html
<nav class="tabbar hig-glass" aria-label="Main">
  <a href="/today" aria-current="page"><svg aria-hidden="true">…</svg><span>Today</span></a>
  <a href="/library"><svg aria-hidden="true">…</svg><span>Library</span></a>
  <a href="/search"><svg aria-hidden="true">…</svg><span>Search</span></a>
</nav>
```

```css
.tabbar {
  position: fixed; inset-inline: 0; margin-inline: auto; width: fit-content; max-width: calc(100% - 32px);
  bottom: max(12px, var(--hig-safe-bottom));
  display: flex; gap: 4px; padding: 4px; border-radius: var(--hig-radius-bar);
}
.tabbar a {
  min-width: 64px; min-height: var(--hig-hit); padding: 6px 12px; border-radius: var(--hig-radius-bar);
  display: grid; justify-items: center; gap: 2px;
  font-size: var(--hig-caption2); color: var(--hig-label); text-decoration: none;
}
.tabbar a[aria-current="page"] { color: var(--hig-accent-text); background: var(--hig-fill-3); }
@media (width >= 48em) {
  .tabbar { bottom: auto; top: max(12px, var(--hig-safe-top)); }
  .tabbar a { grid-auto-flow: column; align-items: center; gap: 6px; font-size: var(--hig-subhead); }
}
```

Rules that carry over unchanged:
- Tabs are links to sections. No actions (compose, add) in the tab bar; those go in a toolbar.
- Three to five tabs in compact width. No overflow "More" tab if you can avoid it.
- Every tab has an icon and a one-word label. Use filled icons. Mark the current one with more than color (`aria-current`, a background, a filled variant).
- Never disable or hide a tab. An empty section explains itself.
- Keep the bar visible on every screen of the section; hide it only under a modal.
- Each tab keeps its own navigation state: returning to a tab returns to where the person was, including scroll position.
- Badges only for things that need attention, with an accessible name ("Inbox, 3 unread").
- Keep the bar monochrome when the content is colorful.

## Sidebar and split view (HIG: `sidebars`, `split-views`)

For regular width, apps with many sections or user collections, and list-detail hierarchies.

```css
.split { display: grid; grid-template-columns: 1fr; }
@media (width >= 48em) {
  .split { grid-template-columns: minmax(14rem, 18rem) minmax(0, 1fr); }
}
@media (width >= 72em) {
  .split.three { grid-template-columns: minmax(14rem, 18rem) minmax(18rem, 24rem) minmax(0, 1fr); }
}
.sidebar { position: sticky; top: 0; height: 100dvh; overflow-y: auto; }
```

- In compact width the split view collapses to a stack: the list is one page, the detail is the next, with a back control. Make both real URLs so the browser's back button and deep links work.
- Keep the selected row highlighted in every column that leads to the detail (`aria-current="true"` or `aria-selected` in a listbox).
- At most two levels in a sidebar. A deeper hierarchy gets a middle list column.
- Let people collapse the sidebar; do not start with it hidden. Offer a visible toggle button, and consider a keyboard shortcut.
- The sidebar is part of the control layer: it can be glass over content that extends beneath it. If it is a plain panel, use a secondary background, not glass.
- Use `<nav>` with a label; group with headings or `<details>` for collapsible groups.
- The same component can be a bottom tab bar in compact width and a sidebar in regular width; drive both from one list of sections.

## Toolbar (HIG: `toolbars`)

Title, navigation and actions for the current view. It floats at the top; on compact width a second group may float at the bottom.

```html
<header class="toolbar">
  <div class="group hig-glass"><button class="hig-hit" aria-label="Back">‹</button></div>
  <h1>Inbox</h1>
  <div class="group hig-glass">
    <button class="hig-hit" aria-label="Filter">…</button>
    <button class="hig-hit" aria-label="More">…</button>
  </div>
  <button class="primary">Done</button>
</header>
```

- Leading: back and sidebar toggle, then the title. Center: common actions (the first to collapse when narrow). Trailing: items that must stay, search, a More menu, and the one primary action.
- At most about three groups. Each group shares one glass capsule; icons inside it need no borders of their own.
- One primary action, trailing, with a tinted background. Every other bar control is monochrome.
- Icons for familiar actions, each with an accessible name and, on hover-capable devices, a tooltip. Use text where no icon is clear ("Edit"). Do not put a text button directly beside another without space.
- Back is a chevron and Close is an ✕, not the words. In a browser tab, the in-page back control must agree with the browser's back button: same destination.
- Title: a word or short phrase, not the product name. A large title in the content that collapses into the bar on scroll helps orientation on phones.
- No opaque bar background and no bottom border. Use the scroll edge effect below.
- When the bar narrows, move center items into the More menu in a defined order; never let them wrap or clip.
- Hide bars only for immersive content, and bring them back on tap or pointer movement.

## Scroll edge effect (HIG: `scroll-views`)

Under Liquid Glass, bars have no solid background. Content fades and blurs as it passes beneath them so the controls stay legible. `assets/hig.css` has the recipe as `.hig-scroll-edge`: a fixed, non-interactive strip behind the bar and above the content.

```html
<div class="hig-scroll-edge hard" style="--hig-edge: calc(52px + var(--hig-safe-top))"></div>
```

- Use it only where content scrolls behind floating controls; it is not decoration.
- One per scrolling pane. In a split view each pane that scrolls on its own gets its own (`position: sticky` inside the pane), at the same height.
- Use the `hard` variant when the bar shows a text title or many controls; the soft default suits a bar of a few glass buttons.
- With Reduce Transparency it becomes a solid background with a separator line; the recipe handles this in browsers that report the setting. Safari does not (checked December 2026), so the bar must be readable as it is, and the recipe also makes it near solid under Increase Contrast.
- Large title: put the title in the content as an `<h1>` and show the small title in the bar once the `<h1>` has scrolled under it (an `IntersectionObserver` on the heading).

## Search (HIG: `search-fields`, `searching`)

- Placeholder says what can be searched ("Search recipes"). Use `<input type="search">` inside `<search>` or `role="search"`, with `enterkeyhint="search"`.
- Search as people type, show recent searches (with a way to clear them) and suggestions, most relevant results first, grouped.
- Placement follows the HIG: on phones, a search tab at the trailing end of the tab bar or a field in a bottom bar where thumbs reach; in regular width, the trailing side of the toolbar, or the top of the sidebar when it filters the sidebar. Put an inline field directly above a list only when it filters that list.
- One obvious place for site-wide search. Show the scope when it is narrower than everything.
- Do not focus the field automatically on touch devices unless search is all the screen does: focusing raises the keyboard and hides half the page.
- Command-F belongs to the browser. Offer `/` or Command-K for app search and do not intercept the browser's own shortcuts.

## Sheets (HIG: `sheets`)

A scoped task tied to the current context: a form, a picker, a share dialog. Use `<dialog>`.

```html
<dialog class="sheet hig-elevated" aria-labelledby="sheet-title">
  <header>
    <button type="button" class="hig-hit" data-close>Cancel</button>
    <h2 id="sheet-title">New Event</h2>
    <button type="submit" form="event" class="primary">Add</button>
  </header>
  <form id="event" method="dialog">…</form>
</dialog>
```

```css
.sheet {
  border: 0; padding: 0; margin: auto auto 0; width: 100%; max-width: 100%; max-height: calc(100dvh - var(--hig-safe-top) - 12px);
  border-radius: var(--hig-radius-card) var(--hig-radius-card) 0 0; background: var(--hig-bg);
  padding-bottom: var(--hig-safe-bottom);
}
.sheet::backdrop { background: rgb(0 0 0 / 0.3); }
@media (width >= 48em) {
  .sheet { margin: auto; width: min(36rem, 100% - 2rem); border-radius: var(--hig-radius-card); }
}
```

- `showModal()` gives focus trapping, Escape to close and an inert page behind. Return focus to the control that opened it, and do it yourself: Safari does not focus a button when it is clicked, so the browser's automatic focus return has nothing to go back to. Keep a reference to the opener and call `focus()` on close.
- The sheet's header stays put and its body scrolls (`overflow-y: auto; overscroll-behavior: contain`). When the keyboard opens, keep the focused field and the confirm button in view.
- Backdrop click: a click whose target is the `<dialog>` itself and whose point lies outside its bounding box.
- The one overlay allowed above a sheet is an alert, such as the unsaved-changes prompt.
- Cancel on the leading side, the confirming action on the trailing side, title between. A confirming button always comes with Cancel or Back. Never Cancel, Back and Done all at once.
- One sheet at a time. If a sheet leads to another, close the first.
- In compact width it rises from the bottom; a partial-height (medium) sheet is right for short content and can expand. Show a grabber if it resizes, and make the grabber a real button so it works without dragging. In regular width it becomes a centered card.
- Dismiss by Cancel, Escape, backdrop click and, on touch, swipe down. If there are unsaved changes, any of those asks first ("Discard Changes" / "Keep Editing").
- Long or immersive flows get a full page, not a sheet.
- A nonmodal sheet (a formatting palette beside the content) uses `show()` or the `popover` attribute and must not block the page.

## Alerts and confirmation (HIG: `alerts`, `action-sheets`)

Use `<dialog role="alertdialog">` with `showModal()`. Never `window.alert()` or `confirm()` in a designed app, and never style a dialog to imitate a system permission prompt.

- Only for critical information that needs a decision. Not for success messages, not for undoable actions, not on page load.
- Title says what will happen or what happened ("Delete 3 photos?"), never "Error" or "Are you sure?". One or two lines.
- Body text only if it adds something, such as the consequence ("This can't be undone.").
- At most three buttons. Labels are verbs ("Delete", "Keep Editing"), never "Yes" and "No". "OK" only for purely informational alerts.
- In a row, the default button is trailing and Cancel is leading. Stacked, the default is on top and Cancel at the bottom.
- A destructive action is styled red, is never the default (Return must not trigger it), and always has Cancel.
- Escape cancels.
- For a choice that follows directly from an action the person just took (Save, Discard, Cancel on closing), use an action sheet: a bottom sheet of buttons in compact width, a popover from the control in regular width, destructive option first, Cancel last.
- Which to use for delete: if it can be undone, do it at once and offer Undo, with no confirmation. If it cannot be undone and the person chose it deliberately from a clear Delete control, confirm with an action sheet naming the item. Use an alert when the loss is unexpected or larger than the action suggests (deleting an account, discarding unsaved work).
- Undo and other status messages: `role="status"`, placed above the bottom bar, one at a time, with a real Undo button. Keep it at least several seconds, pause the timer while it is hovered or focused, and never use one for an error the person must act on; errors stay next to the problem until fixed.

## Menus and popovers (HIG: `menus`, `context-menus`, `popovers`, `pull-down-buttons`, `pop-up-buttons`)

Use the `popover` attribute or a menu component with `role="menu"`.

- Menu items are verbs in title case. An ellipsis means more input is needed ("Export…").
- Group with separators, most used first. Icons either on every item in a group or on none.
- One level of submenu at most.
- Unavailable items: dimmed in a menu that is always there (an app menu bar); removed from a context menu.
- Destructive items last, in red.
- Context menus (right-click, long press) hold only the most relevant commands, and every one of them is also available somewhere visible. Do not hijack the browser's context menu on text, links or images where people expect Copy and Open in New Tab.
- A pull-down button needs at least three items; for one or two, show buttons. A pop-up button (a `<select>` or listbox) is for one choice among exclusive options.
- Popovers hold a little information or a few related controls, point at their source, close on outside click or Escape, and save what was entered when they close. No popover over a popover. In compact width use a sheet instead.

## Buttons (HIG: `buttons`)

- Hit region at least 44×44 CSS px on touch, 28×28 with a fine pointer. The drawn shape can be smaller; pad the hit area.
- About 12 px between bordered or filled controls, about 24 px between bare text or icon controls.
- In the bars, one tinted control: the primary action. In the content, one or two prominent buttons per view (white text on `--hig-accent-fill`); other content buttons use a gray fill (`--hig-fill`) with `--hig-label` text. Accent-colored text on a gray fill is the familiar iOS look but sits near 4:1, so keep it to bold labels or 18px and up. Distinguish the preferred choice by style, not size: same-size buttons read as a set.
- Colored text uses the `-text` tokens, which hold 4.5:1 on every `--hig-bg` surface in every appearance. The raw system colors are fills and fail 4.5:1 as small text on light backgrounds.
- Three states you must draw: hover (pointer only), pressed (`:active`), focus (`:focus-visible` ring). A button with no press state feels broken on touch.
- Label with a verb in title case ("Add to Cart"). Icon-only buttons need `aria-label`.
- While an action runs, show progress inside the button and change the label ("Checking Out…"); keep the button the same width, and block double submission.
- Use `<button>` for actions and `<a>` for navigation. A `div` or `span` with a click handler has no keyboard access, no role and no focus, so it is unreachable for keyboard, switch and screen reader users; in a review that is a must-fix.

## Lists (HIG: `lists-and-tables`)

- Rows are at least 44 px tall and grow with their text. The whole row is the target when it navigates.
- A row that navigates shows a chevron at the trailing edge; a row that opens details about itself uses an info button. Do not mix the two meanings.
- Grouped (inset) lists: rounded groups on a grouped background, with a header in sentence case above and explanatory footnote text below where needed.
- Selection: navigation lists keep the row highlighted; option lists show a checkmark.
- Swipe actions on rows are a shortcut only. Offer the same actions through a visible button, a context menu or an edit mode.
- Separators are hairlines in the separator color, inset to align with the text.
- Empty state: say what belongs here and offer the action that fills it.
