# System experiences

Condensed from Apple's Human Interface Guidelines (September–October 2026 edition). Numbers are in points unless marked px. If a rule here looks surprising or you need the full wording, read the live page with `python3 scripts/hig_page.py <slug>`. These surfaces are often used more than the app itself, so plan them with the app, not after it.

Contents: Widgets · Live Activities · Notifications · Controls · App Shortcuts · Snippets · Siri · Home Screen quick actions · App Clips

## Widgets (HIG: `widgets`)

Families and contexts
- System small: iPhone (Home, Today View, StandBy, CarPlay, HomeView), iPad (Home, Today, Lock Screen), Mac (desktop, Notification Center), visionOS.
- System medium and large: iPhone/iPad Home and Today; Mac desktop/Notification Center; visionOS.
- Extra large: iPad, Mac, visionOS (not iPhone). Extra large portrait: visionOS only.
- Accessory circular, rectangular: iPhone/iPad Lock Screen; Watch complications and Smart Stack. Inline: Lock Screen and complications. Corner: Watch complications only.

Appearances and rendering modes
- Home Screen appearances: light, dark, clear, tinted. Clear = desaturated, translucent, highlights, Liquid Glass. Tinted = desaturated plus user tint.
- `fullColor`: system families on all platforms; views unchanged.
- `accented`: background removed, replaced by tint (tinted) or Liquid Glass (clear); views split into accent and primary groups (`widgetAccentable(_:)`), each solid color. iPhone/iPad/Mac tint both groups white; Watch tints primary white, accent the face color. Used by system families and Watch accessory widgets.
- `vibrant`: iPhone/iPad Lock Screen, iPhone StandBy in low light (red tint). Desaturates.
- Availability: iPhone full/accented/vibrant; iPad same (vibrant = Lock Screen); Watch full and accented only; Mac full (desktop, NC) and vibrant (desktop), no accented; Vision Pro full and accented.

Content
- Simple idea tied to app purpose; don't just replicate the app icon; prefer content that changes during the day.
- Offer multiple sizes only if they add value; don't stretch small content to fill large.
- Everything shown must relate to the widget's one purpose.
- Brand lightly; logo/app icon usually unnecessary; if needed (multi-source), small, top-right.
- Don't mirror a widget's look inside your app.
- Signed-out: say what signing in adds ("Sign in to view reservations").
- Updates are budgeted, not real-time: show "last updated" text if people look more often than you can refresh; let the system refresh dates/times; don't hide stale data behind placeholders. Use Live Activities for real-time.
- Update animations up to 2 seconds.

Interaction
- Tap outside buttons/toggles launches the app; deep link to the exact content.
- Only simple, relevant buttons/toggles; no app-like layouts; comfortable targets. Inline accessory: one tap target only.

Layout, text, color
- Standard margin 16 pt; tighter groupings 11 pt. Smaller margins on Mac desktop and Lock Screen/StandBy. Match corner radius with `ContainerRelativeShape`.
- Prefer system font, text styles, SF Symbols; custom font sparingly (large text), SF Pro for small. Minimum 11 pt. Never rasterize text.
- iOS, iPadOS, visionOS support Dynamic Type Large to AX5.
- Don't rely on color for meaning (watchOS may invert colors).
- Full-color images in tinted/clear only for media (album art) and smaller than the widget.
- Full color: support light and dark; semantic colors.
- Vibrant: full opacity content; white/light gray primary, darker gray secondary; use opaque grayscale, not white with opacity.

Gallery
- Realistic preview (simulated data if slow). Placeholders: static UI plus semi-opaque shapes.
- Description starts with an action verb, sentence case; no "This widget shows...", "Use this widget to...", "Add this widget".
- Group sizes under one description. Optionally brand the Add button color.

Platform specifics
- iOS/iPadOS Lock Screen (inline above clock; circular and rectangular below): follow complication rules, don't use as launcher; legible at Always On reduced luminance.
- StandBy/CarPlay: two small widgets side by side, scaled up, background removed (mark background removable); large text, limit rich images/color; low light renders red monochrome.
- HomeView: small family only; Modular face up to four widgets, one face per household; Home Screen personalized per household member.
- visionOS: 3D objects that persist; scalable 75-125%; two distance thresholds (simplified: fewer details, larger type, no buttons/toggles; default: more detail), keep shared elements. Mounting: elevated (default, horizontal and vertical) or recessed (vertical only) via `supportedMountingStyles(_:)`; test all frame widths. Treatment: paper (responds to ambient light) or glass (foreground stays bright). Test all tint palettes and lighting.
- watchOS: Smart Stack background defaults black; consider meaningful color (Stocks red/green); supply relevance (RelevanceKit).

iOS sizes pt (screen: small / medium / large / circular / rectangular / inline)
- 430x932, 428x926: 170 / 364x170 / 364x382 / 76 / 172x76 / 257x26
- 414x896: 169 / 360x169 / 360x379 / 76 / 160x72 / 248x26
- 414x736: 159 / 348x157 / 348x357 / 76 / 170x76 / 248x26
- 393x852, 390x844: 158 / 338x158 / 338x354 / 72 / 160x72 / 234x26
- 375x812, 360x780: 155 / 329x155 / 329x345 / 72 / 157x72 / 225x26
- 375x667: 148 / 321x148 / 321x324 / 68 / 153x68 / 225x26
- 320x568: 141 / 292x141 / 292x311 / no accessories
iPadOS canvas then on-screen device size (small / medium / large / XL); system renders large and scales down
- 768x1024, 744x1133: 141, 305.5x141, 305.5x305.5, 634.5x305.5 -> 120, 260x120, 260, 540x260
- 810x1080: 146, 320.5x146, 320.5, 669x320.5 -> 124, 272x124, 272, 568x272
- 820x1180, 834x1194: 155, 342x155, 342, 715.5x342 -> 136, 300x136, 300, 628x300
- 834x1112: 150, 327.5x150, 327.5, 682x327.5 -> 132, 288x132, 288, 600x288
- 954x1373*, 970x1389*: 162, 350x162, 350, 726x350 (canvas = device)
- 1024x1366: 170, 378.5x170, 378.5, 795x378.5 -> 160, 356x160, 356, 748x356
- 1192x1590*: 188, 412x188, 412, 860x412 (canvas = device)
visionOS pt (mm at 100%): small 158x158 (268x268); medium 338x158 (574x268); large 338x354 (574x600); XL 450x338 (763x574); XL portrait 338x450 (574x763).
watchOS Smart Stack pt: 40mm 152x69.5; 41mm 165x72.5; 42mm 176x72.5; 44mm 173x76.5; 45mm 184x80.5; 46mm 194x80.5; 49mm Ultra 3/4 198x81.5; Ultra 1/2 191x81.5.

## Live Activities (HIG: `live-activities`)
- Starts on iPhone/iPad; appears on Lock Screen, Home Screen, Dynamic Island and StandBy (iPhone), Mac menu bar, Watch Smart Stack, CarPlay Dashboard.
- Must support all four presentations: compact, minimal, expanded (touch and hold), Lock Screen.

Rules
- Only for tasks/events with defined start and end; don't exceed 8 hours.
- No ads or promotions. No sensitive info (show innocuous summary or redact, let people choose).
- Match app aesthetic in light and dark. Logo mark without container; never the whole app icon.
- Don't add in-app elements drawing attention to the Dynamic Island.
- Text large, medium weight or heavier; small text sparingly.
- Limited-width contexts (e.g. Dynamic Island in iPhone landscape): compact and minimal must fit a 28 pt diameter circle; abbreviate or use graphics; may use leading only with empty trailing (auto-hidden). API `isDynamicIslandLimitedInWidth`.
- Even, concentric margins; `ContainerRelativeShape` rather than hard-coded radius. Separate blocks with inset container or thick line; don't draw to the Dynamic Island edge.
- Change height dynamically on Lock Screen/expanded to fit content.
- Custom background color only on Lock Screen (not compact/minimal/expanded). Dynamic Island background is black opaque; use bold text/object colors; tint the key line to match content.
- Animations max 2 seconds; none on Always On reduced luminance. Move existing elements rather than remove/re-add; avoid overlaps.
- Tap opens the exact related screen. Buttons/toggles only for essential direct actions (one-time or pause/resume); prefer a single interactive element.
- Make it easy to turn off within the app (e.g. unfollow). Offer an App Shortcut to start it (e.g. Action button).
- Update only when content changes. Alert only for essential updates (alerts light screen, play sound, expand); don't also send push notifications for the same update.
- One activity rotating through multiple events, not several activities.
- End immediately when the task ends. Dynamic Island/CarPlay remove at once; Lock Screen, Mac menu bar, Smart Stack keep it up to 4 hours. Set custom dismissal, usually 15-30 minutes.

Presentations
- Design iPhone first, then adapt.
- Compact: leading plus trailing read as one unit (consistent color/type); as narrow as possible, snug to TrueDepth camera with no padding toward it; balanced widths; don't obscure status bar; both halves link to the same screen.
- Minimal: up to three shown; show live info, not just a logo.
- Expanded: keep relative placement from compact; wrap tightly around camera.
- Lock Screen: don't copy notification layouts; standard margin 14 pt; custom color/opacity sparingly; verify light, dark, Always On; verify auto dismiss button color (`activitySystemActionForegroundColor(_:)`). Shown as a banner on non-Dynamic-Island devices for alerts.
- StandBy: minimal presentation; tap shows Lock Screen view scaled 2x; custom background extends full screen; default background preferred (slightly larger scaling); keep standard margins; check Night Mode red tint.
- CarPlay: compact leading and trailing combined; interactive elements deactivated; optional `ActivityFamily.small` layout.
- macOS: menu bar of paired Mac (compact, minimal, expanded); click opens iPhone Mirroring.
- watchOS: top of Smart Stack, default combines compact halves; tap opens watch app, else a screen with button to open on iPhone. Custom layout may add buttons, but that layout also drives CarPlay: if used while driving, don't include buttons/toggles.

Sizes (pt)
- iPhone 430x932: compact each 62.33x36.67; minimal 36.67-45x36.67; expanded and Lock Screen 408x84-160; limited width 28x28.
- iPhone 393x852: compact 52.33x36.67; minimal same; expanded/Lock 371x84-160; limited 28x28.
- iPad Lock Screen: 500x84-160 (1366x1024); 425x84-160 (1194x834, 1012x834, 1080x810, 1024x768).
- macOS: iOS dimensions. watchOS: same as Smart Stack widget sizes above.
- CarPlay: 240x78, 240x100, 170x78; test widescreen 1920x720, portrait 900x1200, standard 800x480.

## Notifications (HIG: `notifications`)
- Consent required first. Styles: banner, badge, Notification Center; communication notifications show avatars/group names instead of app icon.
- Concise and informative. Don't send multiples for the same thing. Don't instruct people to do tasks in the app (use actions). Errors use alerts, not notifications.
- Foreground app: no notification shown; surface info quietly (badge, insert into view).
- No sensitive, personal or confidential info.
- Title: short, title-style capitalization, no ending punctuation; if only generic, omit and let app name show.
- Body: complete sentences, sentence case, punctuation; don't truncate yourself.
- Provide hidden-preview text (`hiddenPreviewsBodyPlaceholder`), sentence case, e.g. "Friend request", "New comment".
- Don't include app name or icon.
- Custom sound short, distinctive, professional; don't rely on sound; no programmatic vibration.
- Actions: up to four buttons; short title-case labels, no app name; no action that merely opens the app; prefer nondestructive; give context for destructive; add an icon (shown trailing).
- Badges: only unread notification count (not weather, prices, scores, dates); not the sole channel; update promptly (zero removes related items from Notification Center); never fake a badge-like element.

watchOS
- Short look (wrist raise): basic info only, nothing sensitive in title, never the sole channel for critical info.
- Long look: scrollable; system structure fixed (sash on top with icon/name, Dismiss at bottom below custom buttons). Static interface mandatory at minimum (packaged resources; fallback when offline/iPhone unreachable); prefer dynamic too.
- Sash color or blur (blur suits a photo below). Content background transparent by default; white at 18% opacity matches system.
- Up to four custom actions, shared from the iPhone app's registered types.
- Double tap triggers the first nondestructive action: put the most used first.

## Controls (HIG: `controls`)
Platforms: iOS, iPadOS, macOS. Not watchOS, tvOS, visionOS. (Added 2024-06.)
- Button or toggle in Control Center, Lock Screen, Action button. Anatomy: symbol, title, optional value. Lock Screen shows symbol only; Control Center adds title/value at larger sizes; Action button shows symbol/value in Dynamic Island.
- Only actions worth doing without launching the app. Update on interaction, completion, or push; show in-progress state.
- Symbol must convey action alone; toggles need on and off symbols; animate transitions; animate indefinitely during long actions, stop at completion.
- Brand tint applies to toggle on-state.
- Prompt for configuration when added. Action button hint text uses verbs (`controlWidgetActionHint(_:)`). Placeholder if title/value vary.
- Locked: redact title/value (symbol shows off state). Require authentication for security actions.
- Locked camera capture control (iOS 18+): capture only without unlock; same camera UI as app; explain how to add it.

## App Shortcuts (HIG: `app-shortcuts`)
- Max 10 per app; available right after install. Invoked by Siri, Spotlight, Shortcuts, Action button, Apple Pencil squeeze.
- Prefer App schema domains for common app categories; App Shortcuts for features schemas don't cover.
- Cover most common important tasks; at most a single optional parameter with predictable values.
- Missing optional info: ask, with a likely default and short alternatives. Keep phrases simple; gather extra info in later steps.
- Promote with occasional in-app tips (`SiriTipUIView`).
- Responses: snippets for static info/confirmations, Live Activities for ongoing. Full dialogue must carry all critical info (AirPods, HomePod).
- Phrases brief with variants; must include app name (`AppShortcutPhrase`).
- "App Shortcuts" and the "Shortcuts" app: title case, plural; individual "shortcuts" lowercase.
- iOS/iPadOS: Spotlight Top Hit/Shortcuts area; SF Symbol or preview image; order by importance.

## Snippets (HIG: `snippets`)
- Compact view for App Intents results via Siri, Spotlight, Shortcuts. Types: confirmation (system Cancel plus primary with custom label) and result (single Done). Intent with snippet always shows a result; confirmation optional.
- Custom view max height 400 pt.
- Contrast in light and dark; consistent margins; respect text size.
- Deep link for more detail rather than cramming.
- Primary label specific ("Order", not "OK"/"Proceed"); default "Continue" (`ConfirmationActionName`).
- View should convey purpose itself; prefer omitting dialogue text visually (dialogue still spoken).

## Siri (HIG: `siri`)
- Siri AI (Apple Intelligence, supported devices). Expose actions and content via App Intents (intents, entities); adopt App schema domains; annotate onscreen views with entities; donate to Spotlight index; donate actions.
- Use familiar terms. Index personally relevant content rather than everything (mail/messaging may justify all).
- No ads, marketing, or IAP pitches in Siri content. Custom responses only when built-ins fall short.
- Dialogue clear ("Which soup?" not "Which one?"), succinct, no filler or humor; works spoken-only and visual; gender-neutral; open-ended question for long lists; device-independent; omit app name; appropriate language/parental controls; specific error messages.
- Optional custom properties may not appear in every response.
- Call it "Siri", no pronouns. Never impersonate Siri or Apple; don't use "Call 911" or "Hey Siri" as phrases. Translate only "Hey" (e.g. "Dis Siri", "Ehi Siri", "Oye Siri"); never "Siri".

## Home Screen quick actions (HIG: `home-screen-quick-actions`)
iOS, iPadOS only.
- Provide at least one useful action; four total (app actions).
- High-value tasks; dynamic changes must be predictable.
- Succinct title, optional subtitle; no app name; localizable.
- SF Symbols or Quick Action Icon Template; never emoji.

## App Clips (HIG: `app-clips`)
- Fast task or full demo; never require installing the app to finish it. Essential features only; no marketing-only use, no ads, no web views (link to website instead).
- Linear UI: no tab bars, complex navigation or settings; minimal screens/forms; most relevant screen first; no splash screens or launch waits; all assets included; keep small.
- Shareable links. Support Apple Pay. Don't require account before value (else Sign in with Apple). Installed app replaces clip: don't force re-login.
- No background operations; stored data may be deleted; store login off device.
- App promotion: at natural pauses via `SKOverlay`; not repeatedly, not mid-task, not by push.
- Notifications up to 8 hours after launch; ask for extended permission only if task exceeds a day; task-related only, no promos.
- Platform providers: business's branding dominant; handle multiple businesses/locations.
- Card: image 1800x1200 PNG/JPEG, no transparency, photo/graphic not screenshot, avoid text; title max 30 chars, subtitle max 56; verb View (media/info), Play (games), Open (others).
- App Clip Codes: only Apple-generated, unmodified (no filters, glows, gradients, rotation, overlay, animation, dimming, aspect change). NFC-integrated when reachable, scan-only otherwise. Logo only with clear space; omit on disposable or gambling/drinking items; never logo alone. Flat or cylindrical surface (width max 1/6 of circumference); upright.
- Minimums: print 3/4 in (1.9 cm) diameter; digital 256x256 px PNG/SVG; NFC tag 35 mm (code 1.37 in / 3.48 cm), Type 5. Distance:size max 20:1, ideally 10:1. Not smaller than an adjacent QR code. Clear space = center glyph to code ring gap.
- Call to action: "Scan to ..." / "Hold your iPhone near the [object] to launch an App Clip that ...".
- Print: matte, no gloss/reflective laminate; SVG rasterized at 600 ppi+, print 300 dpi+; inkjet (desktop) or flexographic (pro); sRGB to CMYK relative colorimetric, Generic CMYK or Gracol 2013, Delta E 2.5; grayscale printers get grayscale codes.
- Don't translate Apple trademarks; "App Clip(s)", "App Clip Code" title case; remove codes for inactive clips.
