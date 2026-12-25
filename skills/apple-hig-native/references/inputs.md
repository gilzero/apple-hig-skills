# Inputs

Condensed from Apple's Human Interface Guidelines (September–October 2026 edition). Numbers are in points unless marked px. If a rule here looks surprising or you need the full wording, read the live page with `python3 scripts/hig_page.py <slug>`.

Contents: Gestures · Keyboards · Pointing devices · Focus and selection · Apple Pencil and Scribble · Action button · Camera Control · Game controls · Gyroscope and accelerometer

## Gestures (HIG: `gestures`)
- Never rely on one gesture; support keyboard, voice, Switch Control.
- Don't use familiar gestures for app-unique actions, nor custom gestures for standard actions.
- Immediate feedback; indicate when a gesture is unavailable.
- Custom gestures only when necessary: discoverable, easy, distinct, never the only route to an important action. Shortcut gestures supplement (keep the Back button).
- Don't conflict with system gestures.

Standard gestures:

| Gesture | Action | Platforms |
|---|---|---|
| Tap | Activate, select | all |
| Swipe | Reveal actions, dismiss, scroll | all |
| Drag | Move element | all |
| Touch (or pinch) and hold | Reveal more controls | all |
| Double tap | Zoom in/out; open item on touch-display Mac; watch primary action (Series 9+, Ultra 2+) | all |
| Zoom | Zoom, magnify | all but watchOS |
| Rotate | Rotate item | all but watchOS |

iOS/iPadOS extras: three-finger swipe (left undo, right redo); three-finger pinch (in copy, out paste); four-finger swipe switches apps (iPadOS only); shake undo/redo. Games may recognize simultaneous gestures.

macOS (includes touch displays and Sidecar iPad):

| Action | Trackpad | Touch display |
|---|---|---|
| Select | Primary click | Tap |
| Open | Double click | Double tap |
| Scroll | Two-finger slide | One-finger slide |
| Zoom | Pinch | Pinch |
| Rotate | Two fingers around each other | Two fingers around each other |
| Context menu | Secondary click | Touch and hold |
| Drag | Click and drag | Touch and hold, then drag |

Mac touch rules (new, Oct 28, 2026):
- Touch is secondary input; keep layout and element sizes unchanged when supporting it.
- Enlarge tap targets, not controls; standard controls handle this.
- Consider temporary expanded touch variants for small/dense controls (shown on tap, usable while held, linger briefly; system steppers, sliders, dials do this automatically).
- Never touch-only; give touch equivalents for modifier-drag and hover menus.
- Keep iPhone/iPad/trackpad gestures; custom gestures must work for touch and trackpad (use modifier keys if needed).

watchOS double tap (watchOS 11+): scrolls lists, advances vertical tabs, triggers primary action (app, widget, Live Activity) or first nondestructive notification action. No primary action in views with lists, scroll views, or vertical tabs; assign the most-used button.

visionOS: indirect (look and pinch) for UI; direct touch for close objects, infrequent use. Custom gestures need Full Space and hand permission; don't require a specific hand or body position; hand-palm and hand-roll are reserved for system overlays; don't anchor content to hands.


## Keyboards (HIG: `keyboards`)
- Support Full Keyboard Access (iOS, iPadOS, macOS, visionOS).
- iPadOS: keyboard navigation for text fields, text views, sidebars, collections; not for buttons, segmented controls, switches.
- Don't repurpose standard shortcuts; only if the action is meaningless in your app (e.g., Command-I as Get Info without text editing).
- Custom shortcuts only for most frequent actions. Command primary; Shift secondary; Option sparingly; avoid Control. Listed order: Control, Option, Shift, Command.
- Don't list Shift for upper characters (Command-Question mark, not Shift-Command-Slash).
- Don't add a modifier to an existing shortcut for an unrelated command.
- With non-Command modifiers, prefer alphabetic keys (international layouts). System localizes and RTL-mirrors shortcuts.
- Conventions: Command-drag moves as group; Shift-drag-resize keeps aspect ratio; held arrow moves by smallest unit.
- visionOS: descriptive shortcut titles (flat list, no submenu context). Not on watchOS.
- 2025: game key bindings moved to Game controls.

Standard shortcuts (Cmd, Shift, Opt, Ctrl):
- Edit: Cmd-Z undo; Shift-Cmd-Z redo; Cmd-X cut; Cmd-C copy; Cmd-V paste; Shift-Cmd-V paste as; Opt-Shift-Cmd-V paste and match surrounding style; Opt-Cmd-C copy style; Opt-Cmd-V apply style; Ctrl-Cmd-C copy formatting; Ctrl-Cmd-V apply formatting; Cmd-A select all; Shift-Cmd-A deselect all.
- Text: Cmd-B bold; Cmd-I italic; Cmd-U underline; Cmd-Left bracket left align; Cmd-Right bracket right align; Cmd-Pipe center; Cmd-Colon Spelling window; Cmd-Semicolon find misspellings; Cmd-T Fonts; Shift-Cmd-C Colors; Cmd-Hyphen decrease size; Shift-Cmd-Equal increase size.
- Find: Cmd-F Find; Opt-Cmd-F jump to search field; Cmd-G next; Shift-Cmd-G previous; Cmd-E use selection for find; Cmd-J scroll to selection; Ctrl-Cmd-D define word.
- Documents: Cmd-N new; Cmd-O open; Cmd-S save; Shift-Cmd-S duplicate/Save As; Cmd-P print; Shift-Cmd-P page setup.
- Windows/app: Cmd-W close window; Shift-Cmd-W close file and its windows; Opt-Cmd-W close all; Cmd-M minimize; Opt-Cmd-M minimize all; Cmd-H hide app; Opt-Cmd-H hide others; Cmd-Q quit; Cmd-Comma settings; Cmd-Question mark Help; Cmd-I Info window; Opt-Cmd-I inspector; Ctrl-Cmd-F full screen; Opt-Cmd-T show/hide toolbar; Cmd-Grave next window; Shift-Cmd-Grave previous; Opt-Cmd-Grave window drawer.
- Cancel: Esc cancel current action; Cmd-Period cancel operation.
- System (don't claim): Cmd-Space Spotlight; Opt-Cmd-Space Spotlight results; Ctrl-Cmd-Space special characters; Cmd-Tab / Shift-Cmd-Tab app switch; Shift-Tab reverse navigation; Ctrl-Tab / Ctrl-Shift-Tab next/previous control group; Opt-Cmd-Esc Force Quit; Ctrl-F1 full keyboard access; Ctrl-F2 menu bar; Ctrl-F3 Dock; Ctrl-F4 / Ctrl-Shift-F4 windows; Ctrl-F5 toolbar; Cmd-F5 VoiceOver; Ctrl-F6 / Ctrl-Shift-F6 panels; Ctrl-F7 keyboard access override; F11 desktop; F12 Dashboard; Ctrl-Cmd-Eject restart; Ctrl-Opt-Cmd-Eject shut down; Shift-Cmd-Q / Opt-Shift-Cmd-Q log out; Opt-Cmd-D Dock; Opt-Cmd-8 zoom toggle; Ctrl-Opt-Cmd-8 invert; Opt-Cmd-Equal / Opt-Cmd-Hyphen screen zoom; Ctrl-Opt-Cmd-Comma / Period contrast; Opt-Cmd-Slash font smoothing; Shift-Cmd-3/4 screenshot (add Ctrl for Clipboard); Ctrl-Space / Ctrl-Opt-Space input source; Cmd-Left/Right arrow keyboard layout script.
- Selection: Shift-arrow extends by character/line; Opt-Shift-arrow by word/paragraph; Shift-Cmd-arrow to line/document boundary; Ctrl-arrow moves focus between cells/values.

## Pointing devices (HIG: `pointing-devices`)
- Don't redefine systemwide trackpad gestures; same results across pointer, touch, eyes, keyboard (incl. Option-drag).
- Pointer should reveal auto-hidden controls.
- iPadOS: pointer doesn't replace touch. Support band selection in custom multi-select views (UIBandSelectionInteraction). Content effects:
  - highlight (Liquid Glass shape): controls in a Liquid Glass container; default for bar buttons, tab bars, segmented controls, edit menus.
  - lift: standalone Liquid Glass control or small opaque element (app icons, Control Center buttons).
  - hover: large elements; custom scale, tint, shadow.
- Hit region padding: about 12 pt around bezeled elements, about 24 pt around bezel-less. Contiguous hit regions for custom bar buttons.
- Hover: don't scale table rows or crowded elements (tint only); no shadow without scale.
- No gratuitous effects; simple custom pointers; no instructional text on pointers; value annotations OK. UIPointerAccessory (e.g., `plus` to `circle.slash`).
- macOS behaviors: primary click, secondary click (context menu), scroll, smart zoom, swipe between pages/full-screen apps, Mission Control, lookup (force click / three-finger tap), tap to click, force click, pinch, rotate, Notification Center, App Exposé, Apps (thumb + three fingers pinch), Show Desktop (spread).
- macOS pointers (AppKit): arrow; closedHand; openHand; contextualMenu; crosshair; disappearingItem; dragCopy (Option); dragLink (Option+Command); iBeam; iBeamCursorForVerticalLayout; operationNotAllowed; pointingHand (links); columnResize; rowResize; frameResize(position:directions:); zoomIn; zoomOut.
- Mac touch, hidden hover controls (new Oct 28, 2026):
  - Give touch access only to essential ones (not tooltips or anything already doable by touch); don't make them permanently visible.
  - Reveal on tap of their location, only relevant ones; hide when done or after a few seconds.
  - Preserve selection.
  - Also put essential ones in a short context menu (touch and hold).
  - Sidebar: tapping header/row reveals its controls; first tap on a hidden control only reveals; second activates; visible until touch leaves sidebar or pointer used.
  - Tabbed window: tapping anywhere reveals selected tab's close button until pointer resumes; after closing by touch, show it on the new tab.
- visionOS: focus follows pointer under gaze automatically. Not tvOS/watchOS.

## Focus and selection (HIG: `focus-and-selection`)
- Use system focus effects; never move focus without user action (exception: focused item disappears during directional navigation; otherwise hide indicator).
- iPadOS/macOS: support focus for content (list items, text and search fields), not buttons/sliders/toggles. tvOS: every element focusable.
- Focused list row: white text on accent-color highlight; unfocused selection: standard text on gray.
- Focus ring for text/search fields; row highlight for lists/collections.
- iPadOS: Tab moves between focus groups (leading to trailing, top to bottom); arrows move within a group; halo (UIFocusHaloEffect) or highlighted appearance; group custom stacks (focusGroupIdentifier); set primary item (UIFocusGroupPriority).
- tvOS: five states (unfocused, focused, highlighted, selected, unavailable); larger focused assets without crowding; no pointer.
- Not on iOS or watchOS.

## Apple Pencil and Scribble (HIG: `apple-pencil-and-scribble`)
- iPadOS only. Mark immediately on contact, no mode or button. All controls must respond to Pencil.
- Use tilt, pressure, azimuth, barrel roll; pressure maps to continuous properties.
- Left- and right-handed layouts; repositionable obscured controls.
- Hover: preview only (mid-range values), never initiate actions; don't vary with height; prefer Pencil-only.
- Double tap: honor system setting (default tool/eraser); custom behaviors off by default with a mode control; no content-modifying or destructive actions.
- Squeeze (Pencil Pro): single discrete, nondestructive, undoable; UI appears near the tip; users may map it to App Shortcuts.
- Barrel roll: marking only, never navigation or UI.
- Scribble: works in all standard text components except password fields; no tap-first in custom fields; offer wherever writing is natural; no autocomplete while writing; hide placeholder on writing start; don't move, resize, or autoscroll the field while writing; give room.
- PencilKit: disable Dark Mode color adaptation when marking PDFs/photos; compact environment lacks tool-picker undo/redo, so add toolbar buttons and consider three-finger gesture.

## Action button (HIG: `action-button`)
- iPhone and Apple Watch only. Offer essential functions as App Shortcuts; no "open app" shortcut.
- Labels: title case, begin with verb, present tense, no articles/prepositions, max three words ("Start Race").
- Don't repeat system setup tips.
- iOS: act without leaving context (Live Activities, snippets).
- watchOS: secondary press advances the primary action (not stop); ideally only one secondary function; Action + side button pauses (except diving).

## Camera Control (HIG: `camera-control`)
- iPhone 16/16 Pro models as stated on the page. Light press opens overlay; light double press shows controls. Sliders and pickers; system zoom and exposure available.
- SF Symbols only (no custom symbols); symbols don't show state.
- Short labels; units on slider values (localizedValueFormat); define prominentValues.
- Keep UI out of overlay areas in both orientations; don't duplicate overlay controls onscreen.
- Enable/disable per mode (can't add/remove at runtime); common controls in the middle; system remembers last used.
- LockedCameraCapture extension for launch from anywhere.

## Game controls (HIG: `game-controls`)
- Support platform default input even with controller support; detect controllers automatically.
- Touch: prefer direct object gestures over virtual buttons; frequent controls min 44x44 pt, secondary 28x28 pt; avoid Home indicator and Dynamic Island; frequent near thumbs outside movement/camera zones; menus at top.
- Visible press state plus sound/haptics; action-depicting artwork (not A/X/R1); hide irrelevant controls; merge actions (double tap, hold).
- Movement left (thumbstick appears where thumb lands), camera right (direct touch pan).
- Controller UI mapping: A activate; B cancel/back; shoulders switch sections; thumbsticks/D-pad move selection; Menu opens settings/pause; Home reserved.
- Show the active controller's labels/glyphs (SF Symbols), not text.
- Controller-required (tvOS, visionOS only): check and prompt (GCRequiresControllerUserInteraction).
- Keyboard: single keys first (I, M, Space); prefer Command over Control on Apple keyboards; cluster near WASD; customizable bindings.


## Gyroscope and accelerometer (HIG: `gyro-and-accelerometer`)
- Use motion data only for tangible benefit; provide a purpose string.
- Outside gameplay, don't use motion for direct UI manipulation.
