# Apple Watch

Condensed from Apple's Human Interface Guidelines (September–October 2026 edition). Numbers are in points. For full wording run `python3 scripts/hig_page.py <slug>`. Useful slugs: `designing-for-watchos`, `complications`, `always-on`, `digital-crown`, `widgets`, `notifications`, `workouts`.

Contents: Deciding what the watch app is · Layout and type · Navigation · Controls on the watch · What watchOS does not have · Designing for watchOS · Complications · Always On · Watch faces · Digital Crown · Workouts · Activity rings

## Deciding what the watch app is (HIG: `designing-for-watchos`)

A watch app is not a small phone app. Interactions last seconds, at arm's length, often while moving, and people meet the app through its complication, Smart Stack widget, notifications and Siri more often than by opening it. Start from those:

1. Which one or two pieces of information does someone need at a glance? That is the complication and the widget.
2. Which one or two actions do they take from the wrist? Those are notification actions, the primary button, the double-tap action and the Action button shortcut.
3. What is left belongs in the app, kept to one or two levels, working without the phone.

Cut everything else. Text entry, long lists, settings and browsing stay on the phone.

## Layout and type (HIG: `layout`, `typography`)

- Default text 16 pt, minimum 12 pt. SF Compact is the system font; complications use SF Compact Rounded. Dynamic Type applies; text must enlarge to at least 140%.
- Hit targets 44×44 pt, minimum 28×28.
- No more than three glyph buttons or two text buttons side by side. Primary actions are full-width capsule buttons; two buttons sharing a row have the same height.
- One purpose per screen, ideally without scrolling. In motion: large type, high contrast, the key value biggest.
- Use background color to say something (Activity's ring colors), not for decoration, and avoid full-screen color on long-lived views such as workouts. Keep default material backgrounds on sheets.
- The watch has no Dark Mode setting; interfaces are dark by default.
- Support autorotation only for content shown to someone else (a QR code).
- Avoid loading indicators; if content takes a second or two, an indicator is better than a blank screen. For long work, say a notification will follow.
- Images: @2x; avoid transparency except in template images.

## Navigation (HIG: `tab-views`, `toolbars`)

- Keep the hierarchy shallow. Three shapes cover almost everything: a vertical `TabView` of full-screen pages turned with the Digital Crown; a list leading to details; a `NavigationSplitView` that opens on the most relevant detail.
- Prefer vertical scrolling and vertical paging. One screen per page where possible; variable-height pages go after fixed-height ones.
- Toolbar buttons sit in the top corners (`topBarLeading`, `topBarTrailing`) or along the bottom (`bottomBar`), over scrolling content, in Liquid Glass. A scrolling `primaryAction` button hides above the top of the list for an important secondary action (New Message in Mail).
- Sheets are full-screen, brief and occasional, never used for navigation. For a choice use an alert or an action sheet (at most four buttons including Cancel, which sits top-leading).
- Double tap (Series 9 and later, Ultra 2 and later) scrolls lists and advances vertical tabs; otherwise it triggers the view's primary action, so assign that to the most-used button, and order notification actions so the first nondestructive one is the common one.
- Every Digital Crown interaction also works by touch.

## Controls on the watch (HIG: `pickers`, `sliders`, `text-fields`)

- Pickers use the Digital Crown wheel style; long lists use the navigation-link style.
- Sliders are stepped or continuous with plus and minus buttons.
- Text fields: minimize typing and prefer lists of choices. A keyboard appears only on larger screens; you set the content type, not the keyboard type. Search opens full-screen input.
- Use the system date and timer text, which fits and updates itself, also in complications.
- Haptics come from `WKHapticType` (notification, up, down, success, failure, retry, start, stop, click); do not overlap or overuse them.
- Sign in with Apple button title is "Sign in" only.
- Maps are static snapshots with at most five annotations; tapping opens Maps.

## What watchOS does not have

Tab bars, sidebars, popovers, context menus, edit menus, pop-up and pull-down buttons, segmented controls, steppers, collections, disclosure controls, boxes, activity views, web views, color wells, Control Center controls, SharePlay, multitasking, undo and redo, printing, full screen mode, and custom entries in the system Settings app. Put the few settings you need at the bottom of the main view.

## Designing for watchOS (HIG: `designing-for-watchos`)
- Viewing distance: about 1 foot. Interactions are short (under a minute). Complications, notifications and Siri are often used more than the app.
- Support quick, glanceable, single-screen interactions; targeted action in one or two gestures.
- Minimize navigation hierarchy depth; use Digital Crown for vertical scrolling and screen switching.
- Proactively show relevant content from on-device data.
- Use complications for watch-face data and deep entry; notifications for timely info plus actions without opening the app.
- Use background color to carry supporting information and materials for hierarchy and sense of place.
- App must function independently, complementing its notifications and complications.
- Inputs: Digital Crown, tap/swipe/drag, Action button, shortcuts, sensors.

## Complications (HIG: `complications`)
Platform: watchOS only (not iOS, iPadOS, macOS, tvOS, visionOS). Prefer WidgetKit for watchOS 9+; ClockKit only for older.
Rules
- Show essential, dynamic content; static launcher complications lose their slot.
- Support all families when possible; where you have nothing useful, show an app image (e.g. icon) that launches the app.
- Consider multiple complications per family (enables shareable watch faces).
- Give each complication its own deep link.
- Privacy: Always On means others can see it; let people hide sensitive data.
- Timeline updates are limited per day and stored entries are limited; choose entry times carefully.
- Ring/gauge: closed = percentage of a whole; open = arbitrary min/max; segmented = app-defined range, rapid changes.
- Tinted mode: system desaturates and applies one color. Don't use color as the only information carrier; supply a tinted image variant if desaturation looks bad.
- Line widths generally 2 pt or more.
- Provide static placeholder images for every complication.
- watchOS 10+: rectangular layouts may appear in Smart Stack; supply meaningful background, relevancy intents, optional custom Smart Stack layout (`WidgetFamily.accessoryRectangular`).

Sizes in pt (px = 2x), order 40mm / 41mm / 44mm / 45-49mm
- Circular (circular mask): image 42 / 44.5 / 47 / 50; closed gauge 27 / 28.5 / 31 / 32; open gauge 11 / 11.5 / 12 / 13; stack 28x14 / 29.5x15 / 31x16 / 33.5x16.5. Text Rounded Medium 12 / 12.5 / 13 / 14.5. Bezel text curves up to nearly 180 degrees before truncating (e.g. Infograph). Placeholders = image sizes.
- Extra-large circular (X-Large face): image 120 / 127 / 132 / 143; open gauge 31 / 33 / 33 / 37; closed gauge 77 / 81.5 / 87 / 91.5; stack 80x40 / 85x42 / 87x44 / 95x48. Text Rounded Medium 34.5 / 36.5 / 36.5 / 41.
- Corner (circular mask): circular 32 / 34 / 36 / 38; gauge and text image 20 / 21 / 22 / 24 (placeholder same). Text Rounded Semibold 10 / 10.5 / 11 / 12.
- Inline utilitarian small (38 / 40-42 / 41 / 44 / 45-49mm): flat 9-21x9 / 10-22x10 / 10.5-23.5x21 (as printed) / N/A / 12-26x12; ring 14 / 14 / 15 / 16 / 16.5; square 20 / 22 / 23.5 / 25 / 26.
- Inline utilitarian large (text plus leading icon, spans bottom): flat same as above, except 41mm 10.5-23.5x10.5.
- Rectangular: large image with title 150x47 / 159x50 / 171x54 / 178.5x56; without title 162x69 / 171.5x73 / 184x78 / 193x82; standard body and text-gauge image 12 / 12.5 / 13.5 / 14.5. Large images get 4 pt corner radius. Text Rounded Medium 16.5 / 17.5 / 18 / 19.5.

Legacy (ClockKit) templates, 38 to 45-49mm ranges; no wearer color
- Circular small: ring 20-26; simple/placeholder 16-21.5; stack 16x7 to 19x9.5.
- Modular small: ring 18-22.5; simple/placeholder 26-34.5; stack 26x14 to 34.5x18.
- Modular large (up to 3 rows): columns/body/table 11-32x11 up to 14.5-44x14.5.
- Extra large: ring 63-79; simple/placeholder 91-121; stack 78x42 to 103.5x53.5.
- In stack sizes, width is a maximum.

## Always On (HIG: `always-on`)
Platforms: iOS (page names iPhone 14 Pro and 14 Pro Max) and watchOS. Not iPadOS, macOS, tvOS, visionOS.
- iPhone shows Lock Screen items (widgets, Live Activities) when set down face up; Watch keeps the app UI while frontmost or in a background session; notifications show on both.
- Redact sensitive data (bank balances, health data, notification content).
- Keep useful glanceable data (pace, heart rate, flight arrival) legible; dim secondary text, images, fills; consider removing rich images and large color areas.
- Keep layout consistent; switch interactive components to unavailable appearance rather than removing them.
- Updates infrequent and subtle (e.g. score changes only).
- Ease motion to rest; don't stop it instantly.

## Watch faces (HIG: `watch-faces`)
watchOS only. Faces (with complications) are shareable (watchOS 7+) from app, website, Messages, Mail, social.
- Show a preview of each shared face (email it from the iOS Watch app; illustrated or Apple hardware bezel).
- Aim to cover all Watch devices. Series 4+ faces include California, Chronograph Pro, Gradient, Infograph, Infograph Modular, Meridian, Modular Compact, Solar Dial; Explorer: Series 3 cellular+. Label supported devices.
- Incompatible face on Series 3 or earlier returns an error: offer an alternative configuration immediately instead of showing the error.
- People without your app are prompted to install it.

## Digital Crown (HIG: `digital-crown`)
Platforms: watchOS, visionOS. Not iOS, iPadOS, macOS, tvOS.
- watchOS 10+: primary navigation input (Smart Stack, Home Screen, vertically paginated tabs, lists, variable-height pages).
- Apps cannot respond to Crown presses (system reserved).
- Back every Crown interaction with a touch equivalent.
- When not needed for navigation, use it to inspect data (World Clock time scrubbing).
- Always give visual feedback to rotation; match change rate to turn speed; don't update so fast that values are hard to select.
- Keep default linear detents unless they clash with your animation (then turn off); tables with very uneven row heights should use linear, not row-based, detents.
- visionOS: volume, immersion amount, recenter, Accessibility settings, exit app; apps don't get direct Crown input (change log 2023).

## Workouts (HIG: `workouts`)
Platforms: iOS, iPadOS, watchOS. Not macOS, tvOS, visionOS.
- During a session show the key metrics (elapsed/remaining time, calories, distance) and relevant controls (lap/interval).
- Don't show irrelevant content (workout list, other app areas) during a workout.
- Visually distinguish an active workout (live metrics, unique layout).
- Pause/resume/stop easy to find and tap; clear feedback on start/stop.
- Explain when sensor data is unavailable (water and heart rate), using wording similar to Apple's Workout app.
- End with a summary; consider including Activity rings.
- Sessions of only a few seconds: discard or ask whether to record.
- In motion: large type, high contrast, most important info easiest to read.

## Activity rings (HIG: `activity-rings`)
Platforms: watchOS (always 3 rings), iOS (`HKActivityRingView`; 3 rings with paired Watch, Move only without), iPadOS. Not macOS, tvOS, visionOS.
- Only for Move, Exercise, Stand. Never replicate, modify, or show other data; never show Move/Exercise/Stand in another ring-like element.
- One person only; label whose (name, photo, avatar).
- Never change ring colors, opacity, or apply filters. Always on black. Enclose in a circle via corner radius, not a circular mask. Keep black visible around outer ring (thin black stroke allowed); no gradient, shadow or effects.
- Outer margin at least the inter-ring distance; nothing may crop or encroach.
- Ring labels/values use the matching ring color (RGB values are images, not in the text source).
- Separate other ring elements with padding, lines, labels, color, scale.
- No Activity rings in notifications; don't duplicate system Activity notifications.
- Never for decoration, background graphics, labels, branding, app icon or marketing.
