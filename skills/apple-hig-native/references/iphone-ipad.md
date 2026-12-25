# iPhone and iPad

Condensed from Apple's Human Interface Guidelines (September–October 2026 edition). Numbers are in points. For full wording run `python3 scripts/hig_page.py <slug>` with `designing-for-ios`, `designing-for-ipados`, `multitasking`, `windows`, `the-menu-bar`, `layout`. iPhone Duo has its own file, `iphone-duo.md`.

Contents: iPhone · iPad · Windows on iPad · The iPad menu bar · Keyboard, pointer and Pencil · One app across iPhone and iPad

## iPhone (HIG: `designing-for-ios`)

People hold an iPhone in one or both hands, a foot or two away, in either orientation, for sessions of a minute or an hour, switching apps constantly.

- Few controls on screen. Keep the primary task and content in front; make secondary actions reachable with one more step (a More menu, a context menu, a swipe).
- Reach: the middle and bottom of the display are easiest. That is why the tab bar and search sit at the bottom, and why swipe-back and row swipe actions must work.
- Adapt to orientation, Dark Mode and Dynamic Type without the person having to do anything.
- Use what the device knows, with permission, instead of asking people to type: location, biometrics, Apple Pay, camera.
- Structure: a floating tab bar at the bottom, a navigation stack per tab with a large title that collapses on scroll, sheets with detents for scoped tasks, full-screen modals for immersive or multistep work.
- Avoid popovers and split views in compact width; use a sheet and a navigation stack.
- Respect the safe area: Dynamic Island, home indicator, rounded corners. Content scrolls under the bars; controls do not sit in unsafe regions.
- The app is resizable even on iPhone: iPhone Mirroring on the Mac lets people change its width and height, and iPhone Duo changes size as it opens.
- A launch screen is required and must look like the first screen, with no text, logo or branding.
- System surfaces to plan for: widgets, Live Activities and the Dynamic Island, Home Screen quick actions, Spotlight, App Shortcuts, the Action button, Control Center controls, the share sheet. See `system-experiences.md`.

## iPad (HIG: `designing-for-ipados`)

People hold an iPad, prop it on a stand or dock it to a keyboard, up to about three feet away, using touch, keyboard, trackpad and Apple Pencil, often together, for anything from a quick action to hours of work.

- Use the large display to show more at once. Minimize modal interfaces and full-screen transitions: a split view instead of pushing a new screen, a popover or an inspector instead of a sheet, a page or form sheet instead of a full-screen modal.
- Choose size and density from viewing distance and input, not from "it is a tablet".
- Structure: a tab bar near the top, optionally `sidebarAdaptable`; `NavigationSplitView` with two or three columns for hierarchies; a toolbar that can share the top row with the tab bar and that people can customize.
- Search goes at the trailing side of the toolbar, at the top of the sidebar when it filters the sidebar, or in its own tab or sidebar item.
- Never present the iPhone layout scaled up, and never stretch a single column across the full width; constrain readable width or add a column.
- Support both orientations and every window size.
- Drag and drop within the app and between apps is expected: move within a container, copy between containers and between apps.
- Context menus on touch and hold and on secondary click; consider one on empty space for creating items.
- The iPad app should move to the Mac gracefully, since iPad apps run there.

## Windows on iPad (HIG: `windows`, `multitasking`)

Since iPadOS 26, an app runs full screen or in a freely resizable window, and an app can have several windows. The app neither controls nor learns the arrangement, so it must work at any size.

- Design for narrow, compact and intermediate widths as well as full screen. Size classes change while the app runs.
- Window controls sit at the leading edge of the toolbar in windowed mode. Leading toolbar items must shift inward and not sit under them.
- Do not draw your own window frame or controls.
- Offer "Open in New Window" in context menus and the File menu where it makes sense (`OpenWindowAction`); consider pinch-to-open on a collection item.
- The system remembers window size and position; restore the content state to match.
- Say "window" in the interface, not "scene".
- A full-screen experience may ask for an extra swipe before the Dock appears; games are the usual case.

## The iPad menu bar (HIG: `the-menu-bar`)

iPad has a menu bar, hidden until the pointer reaches the top edge or the person swipes down from it.

- Order: App, File, Edit, Format, View, app-specific menus, Window, Help. There is no Apple menu and no menu extras, and the app menu has no About, Services or Hide items.
- It supplements the interface. Because it is hidden, every function must also be reachable on screen. Do not use it as a catch-all.
- Show unavailable commands dimmed, never hidden. Use the standard shortcuts.
- "AppName > Settings" opens the app's page in the Settings app; in-app preferences get a separate item below it.
- Consider listing the app's tabs in the View menu with keyboard shortcuts.
- Rows are taller than on the Mac, so group with submenus more readily.

## Keyboard, pointer and Pencil (HIG: `keyboards`, `pointing-devices`, `apple-pencil-and-scribble`)

- Holding Command shows the app's shortcuts. Provide the standard ones (`inputs.md`) and a few custom ones for frequent actions.
- Keyboard focus moves through content (lists, text fields, sidebars, collections), not through buttons, switches and segmented controls. Tab moves between focus groups; arrow keys move within one.
- The pointer adapts to what is under it: a highlight effect for controls in a glass container (bar buttons, tab bars, segmented controls), lift for standalone glass controls and small opaque elements, hover for large elements. Hit regions extend about 12 pt around bezeled elements and about 24 pt around elements without one.
- The pointer supplements touch and never replaces it. Reveal hidden controls on hover, and also by touch.
- Apple Pencil marks the instant it touches, with no mode to enter, and every control responds to it. Scribble works in all standard text fields except password fields. Details are in `inputs.md`.

## One app across iPhone and iPad

- One information architecture, expressed with adaptive containers: `TabView` with `sidebarAdaptable`, `NavigationSplitView`, `ViewThatFits`, size-class conditions. The containers collapse and expand; you do not write two layouts.
- Same functions everywhere. A larger size shows more levels at once and promotes overflow items to visible buttons.
- Keep groupings and placements consistent so that people who use both find things in the same relative place.
- Keep the same search placement logic and the same primary action position (trailing, prominent).
- Sheets: medium detent on iPhone, form or page sheet on iPad; popovers on iPad become sheets in compact width automatically with standard presentation.
