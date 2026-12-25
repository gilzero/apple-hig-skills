# Mac

Condensed from Apple's Human Interface Guidelines (September–October 2026 edition). Numbers are in points. For full wording run `python3 scripts/hig_page.py <slug>`. Useful slugs: `designing-for-macos`, `the-menu-bar`, `windows`, `toolbars`, `sidebars`, `keyboards`, `pointing-devices`, `mac-catalyst`.

Contents: What makes a Mac app · Bringing an iPhone or iPad design to the Mac · Mac with a touch display · Windows · The menu bar · Dock menus · Outline views · Column views · Panels · Tab views · Token fields · Combo boxes · Rating indicators · Path controls · Mac Catalyst

## What makes a Mac app (HIG: `designing-for-macos`)

People sit at a Mac, with a large display (often several), a keyboard and a pointer, for anything from a quick task to hours of focused work, with many apps open.

- Use the space: more content in fewer nested levels, less modality, at a comfortable density. Body text is 13 pt and controls are 28 pt, not the 17 and 44 of iOS.
- Windows are the person's to resize, move, hide and take full screen. Support every size down to a sensible minimum and restore size, position and state on relaunch.
- Every command lives in the menu bar. Toolbars and context menus are shortcuts to a subset; they can be hidden or customized, so they are never the only route.
- Standard keyboard shortcuts work, and the app is usable from the keyboard alone. The list is in `inputs.md`.
- Precise pointer input: hover states, tooltips (`help(_:)`), secondary click for context menus, drag and drop in and out of the app, multiple selection.
- Personalization: customizable toolbars, show and hide panes, the person's accent color and sidebar icon size.
- Nothing critical at the bottom edge of a window or sidebar; windows are often partly off-screen.
- Dark Mode and Increase Contrast apply; Dynamic Type does not. Use the dynamic system font variants to match controls.
- Settings open with Command-Comma from the app menu, in a window with a toolbar of panes, never from a toolbar button in the main window.
- A sheet is modal to its window only. For long tasks open a window; for repeated adjust-and-observe use a panel or inspector.

## Bringing an iPhone or iPad design to the Mac

| On iPhone or iPad | Usual Mac counterpart |
|---|---|
| Tab bar | Sidebar in a split view (a `sidebarAdaptable` tab view becomes one); list the sections in the View menu |
| Navigation stack pushing full screens | Split view columns showing list and detail together |
| Bottom toolbar, floating action button | Window toolbar items, each also a menu command |
| Sheet for editing an item | Inspector pane, popover, or a separate window |
| Popover used as an inspector | Inspector pane |
| Swipe actions on rows | Context menu plus menu bar commands; swipe may remain as an extra |
| Pull to refresh | Automatic refresh plus a View > Reload command with Command-R |
| Touch and hold | Secondary click |
| Page control | Add Next and Previous buttons |
| In-app settings screen | Settings window (Command-Comma) |
| Share button | Toolbar Share item and a File > Share submenu |

Never ship the iPad layout unchanged inside a Mac window.

## Mac with a touch display (HIG: `designing-for-macos`, `gestures`, `pointing-devices`)

Guidance added October 28, 2026 (pages `designing-for-macos`, `gestures`, `pointing-devices`).

- Touch is a secondary input on the Mac: people reach forward for brief, deliberate interactions. Keyboard and pointer remain primary.
- Do not change the layout, control size or density for touch. Enlarge tap targets, not the controls; standard controls do this, and system steppers, sliders and dials show a temporary expanded touch variant.
- Nothing may be touch-only. Give touch an equivalent for modifier-drags and hover-revealed menus.
- Controls that appear on hover: reveal the essential ones when their location is tapped, hide them again when done or after a few seconds, preserve the selection, and also list them in a short context menu (touch and hold).
- In a sidebar, tapping a header or row reveals its hidden controls; the first tap on a hidden control only reveals it and the second activates it.
- Gestures: tap selects, double tap opens, one-finger slide scrolls, pinch zooms, touch and hold opens the context menu, touch and hold then drag moves.

## Windows (HIG: `windows`)
- Primary window (main navigation/content) vs auxiliary (one task, no app navigation, has close button).
- Adapt fluidly to any size. Don't open new windows by default unless it makes sense; offer "open in new window" via context menu or File menu (`OpenWindowAction`).
- **Don't build custom window frames/controls** or imitate them. Say "window", not "scene".
- iPadOS (June 2025): Full screen or Windowed (free resize; size/position remembered). **Window controls must not cover leading toolbar items**; shift buttons inward. Consider pinch to open item in new window (`UIWindowScene.ActivationInteraction`, `collectionView(_:sceneActivationConfigurationForItemAt:point:)`). `QLPreviewSceneActivationConfiguration` for single-file viewing (app must support multiple windows).
- macOS: states Main, Key (one only), Inactive (no materials, gray controls). Custom windows must use system appearances per state. **No critical info/actions in a bottom bar**; if used, small amounts only; otherwise use inspector.
- visionOS: default window 1280x720 pt, placed about 2 m away (appears about 3 m wide). Keep glass background; set min and max sizes; minimize 3D depth (use a volume). Volumes: at most one extra ornament preferred, not on same edge as toolbar/tab bar.
- Not supported in iOS, tvOS, watchOS.

## The menu bar (HIG: `the-menu-bar`)
- Order: App, File, Edit, Format, View, app-specific, Window, Help. macOS adds Apple menu (leading) and extras (trailing).
- Use system default menus/order. **Always show all items; disable, don't hide.** Standard icons and standard shortcuts; custom shortcuts only when necessary. Prefer one-word menu titles (else title case). **All commands must be in the menu bar.**
- App menu order: About AppName (name ≤16 characters, no version; separator after), Settings… (app-level only; document settings go in File), app-specific items, Services, Hide AppName, Hide Others, Show All, Quit AppName (Option: Quit and Keep Windows).
- File order: New Item, Open (ellipsis if a picker is needed), Open Recent (names not paths, newest first, Clear Menu), Close (Option: Close All), Close Tab (Option: Close Other Tabs; consider Close Window), Close File, Save (also autosave; format choice via pop-up in Save sheet), Save All, Duplicate (preferred over Save As/Export/Copy To/Save To; Option: Save As), Rename…, Move To…, Export As… (only for unusual formats), Revert To, Page Setup… (document-specific only), Print…. Rename or remove File menu if no files.
- Edit order: Undo, Redo (name the target, e.g. Undo Typing), Cut, Copy, Paste, Paste and Match Style, Delete (not "Erase"/"Clear"), Select All, Find (may belong in File for file search), Spelling and Grammar, Substitutions, Transformations, Speech, Start Dictation and Emoji & Symbols (added by system).
- Format: Font, Text. Omit if no text formatting.
- View: Show/Hide Tab Bar, Show All Tabs/Exit Tab Overview, Show/Hide Toolbar, Customize Toolbar, Show/Hide Sidebar, Enter/Exit Full Screen. Provide View menu even with one item. Titles reflect current state. No window navigation here.
- App-specific menus between View and Window: mirror hierarchy; general/frequent first.
- Window (provide even for one window): Minimize (Option: All), Zoom (Option: All; not for full screen), Show Previous Tab, Show Next Tab, Move Tab to New Window, Merge All Windows, Enter/Exit Full Screen (only if no View menu), Bring All to Front (Option: Arrange in Front), open windows alphabetically (no panels/modals). Optional show/hide panel items (not fonts/colors). No close or view-customizing commands.
- Help (trailing end): Send AppName Feedback to Apple, AppName Help (Help Book adds search; `NSHelpManager`), separator, few extra items.
- Dynamic (modifier) items: never the only way; mainly menu bar; single modifier only (`isAlternate`).
- **iPadOS (added June 2025)**: hidden until pointer to top or swipe down; centered; no extras, no Apple menu, no About/Services/visibility items; window controls appear in it when full screen. Ensure all functions reachable in the UI; don't use as catch-all. "AppName > Settings" opens the app's page in iPadOS Settings; in-app preferences get a separate item beneath. Consider tabs as View menu items with key bindings. Use submenus more (taller rows).
- macOS extras (`MenuBarExtra`): symbol/template icon (black and clear), bar height **24 pt**; **show a menu, not a popover** (unless too complex); user opts in (may offer at setup); don't rely on visibility; also offer a Dock menu.
- Not supported in iOS, tvOS, visionOS, watchOS.

## Dock menus (HIG: `dock-menus`)
- Secondary-click Dock icon. Every custom item also available elsewhere. High-value items: open/recent windows, actions useful when app isn't frontmost (e.g. new mail, compose).
- iOS/iPadOS equivalent: Home Screen quick actions.

## Outline views (HIG: `outline-views`)
- Hierarchical data (non-hierarchical: table); often leading side of split view. Hierarchy in first column only.
- Headings: title case, no punctuation or trailing colon; required when multi-column.
- Click to sort (again to reverse, per hierarchy level); resizable columns; disclosure triangles, Option-click expands all; **persist expansion state**.
- Consider alternating rows, single-click edit (double-click may open), middle truncation, toolbar search field.

## Column views (HIG: `column-views`)
- Deep hierarchy with frequent back-and-forth and no sorting need; else table. Root in first column; preview/info for leaf items; resizable columns.
- iPadOS/visionOS: use a split view.

## Panels (HIG: `panels`)
- Floating supplementary controls/inspector for the active window. Info window with fixed content = regular window. Elsewhere use a modal view.
- Prefer sliders/steppers over typing or item selection.
- Title: short noun phrase, title case. Show all panels when app is active, hide when inactive. Keep out of Window menu's documents list; avoid minimize button.
- Menu items: "Show Fonts", "Show Inspector" without "panel".
- HUD (`hudWindow`): prefer standard panels; HUD only for media apps, when a standard panel would obscure content, and without controls (only disclosure triangle matches). Keep style across modes, sparing color, small.

## Tab views (HIG: `tab-views`)
- Closely related panes; a pane's controls affect only that pane. Labels: nouns, title case.
- **No more than six tabs** (page also says for six or more consider another design, e.g. pop-up menu). Don't use a pop-up button to switch tabs unless too many panes.
- Tabs at top; usually inset with window-body margin. `NSTabView`.
- Not supported in iOS, iPadOS, tvOS, visionOS; on iOS/iPadOS use a segmented control (for app sections use a tab bar).

## Token fields (HIG: `token-fields`)
- Text becomes selectable/draggable tokens (e.g. recipients). Comma tokenizes by default; consider Return too. Token context menu for options. Suggestions are immediate by default; consider a delay.

## Combo boxes (HIG: `combo-boxes`)
- Text field + pull-down; custom values aren't added to list. Meaningful default from the list; introductory label (title case, colon); items no wider than the field.

## Rating indicators (HIG: `rating-indicators`)
- Stars by default; whole symbols only (rounds), fixed spacing. Allow inline editing; custom symbols must read clearly.
- Not supported in iOS, iPadOS, or other non-macOS platforms.

## Path controls (HIG: `path-controls`)
- Standard (linear, hides middle items) or pop up; editable allows drag (pop up adds Choose). Window body only, not toolbar or status bar.

## Mac Catalyst (HIG: `mac-catalyst`)
Platforms: iPadOS to macOS.
- Good candidates support drag and drop, keyboard navigation/shortcuts, resizable multitasking, multiple scenes. Poor fit: apps dependent on gyroscope, accelerometer, rear camera, HealthKit, ARKit, or handwriting/marking/navigation.
- Automatic: pointer and focus, window management, toolbars, text editing/context menus, file management, menu bar, Settings.
- iPad idiom (default, "Scale Interface to Match iPad"): scaled to 77% (17 pt becomes 13 pt). Mac idiom: 100%, sharper and possibly more efficient; audit layout, consider separate asset catalog, use text styles not fixed sizes, avoid fixed view/layout sizes.
- Only appearance customizations that macOS also supports.
- Never just show the iPad layout in a window.
- Tab bar becomes sidebar split view (preferred) or segmented control (flat hierarchy); list top-level items in View menu. Page controls: add Next/Previous buttons.
- Gestures auto-map: tap = click (mouse left/right), touch-and-hold = click-hold, pan = drag; pinch/rotate on trackpad go to view under pointer.
- Create a macOS app icon.
- Layout: multiple columns, regular size classes, reflow on resize, inspector instead of popover, move controls to toolbar and list them in the menu bar, top-down flow, move buttons off side/bottom edges.
- Menu bar contains all commands (`UIKeyCommand`, `UIMenuBuilder`, `UICommand`); context menus convert automatically; aim for one on every object.
