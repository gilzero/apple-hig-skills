# Patterns and writing

Condensed from Apple's Human Interface Guidelines (September–October 2026 edition). Numbers are in points unless marked px. If a rule here looks surprising or you need the full wording, read the live page with `python3 scripts/hig_page.py <slug>`.

Contents: Launching · Loading · Onboarding · Feedback · Modality · Searching · Settings · Entering data · Going full screen · Multitasking · Drag and drop · File management · Undo and redo · Managing accounts · Managing notifications · Offering help · Charting data · Collaboration and sharing · Playing audio · Playing video · Playing haptics · Printing · Ratings and reviews · Privacy · Writing · Inclusion · Right to left · Branding

## Launching (HIG: `launching`)
- Launch instantly; people may not want to wait more than a couple of seconds.
- Launch screen: provide where required (iOS, iPadOS, tvOS). macOS, visionOS, watchOS don't require one.
- Launch screen must be nearly identical to the first screen, matching current orientation and appearance mode. If the first transition is a solid color, show only that color.
- No text on launch screen (it isn't localized). No ads, logos, branding, or splash/About look, unless a fixed part of the first screen. No artistic expression.
- Splash screen, if needed, goes at the start of onboarding (or right after launch if there is no onboarding).
- Restore previous state in detail: scroll position, windows in same state and location.
- iOS/iPadOS: launch in current orientation; single-orientation apps launch in that one; landscape-only must work rotating left or right.
- tvOS: launch screen is static; live-viewing apps may auto-play after a few seconds of inactivity.
- visionOS: consider launching in the Shared Space even if fully immersive.

## Loading (HIG: `loading`)
- Show something immediately (placeholder text, graphics, animation); never a blank wait. Replace as content arrives.
- Let people do other things while content loads in background.
- Long loads: offer tips/hints; estimate remaining time so content neither cuts off nor repeats.
- Download large assets in background (Background Assets framework).
- Loading longer than "a moment or two": use progress indicator. Determinate when duration known, indeterminate when not. Games may use custom loading views.
- watchOS: avoid loading indicators; but if content needs a second or two, an indicator beats a blank screen.


## Onboarding (HIG: `onboarding`)
- Fast, fun, optional; happens after launch, not part of it.
- Teach through interactivity; prefer contextual tips (TipKit) placed near the relevant UI over one long flow.
- Prerequisite onboarding must be brief and not require memorizing.
- Skippable tutorial: don't show again on later launches; keep it findable (help, account, settings).
- Don't teach system or device usage.
- Splash: just long enough to absorb at a glance.
- Don't let large downloads block first use.
- Avoid licensing text in onboarding (App Store handles it).
- Postpone nonessential setup; ship reasonable defaults.
- Permission requests belong in onboarding only if the app can't function without them; otherwise ask at first use.
- Don't ask for ratings or purchases before people have experienced the app.

## Feedback (HIG: `feedback`)
- Match delivery to significance: status passive and near the items; data-loss warnings interrupt.
- Use multiple channels (color, text, sound, haptics) so it works silenced, not looking, or with VoiceOver.
- Alerts only for critical, ideally actionable info.
- Warn before unexpected, irreversible data loss; don't warn when loss is the expected result (Finder trashing).
- Confirm only significant completions (e.g., Apple Pay).
- Say when a command can't be carried out and why.
- watchOS: avoid indeterminate indicators; say a notification will arrive when done.

## Modality (HIG: `modality`)
- Modal only with a clear benefit; keep tasks short and narrow.
- No "app within an app": avoid view hierarchies; if subviews needed, one path, with no buttons mistakable for dismiss.
- Full-screen modal for media, camera, in-depth multistep tasks.
- Always an obvious dismissal following platform convention: iOS/iPadOS/watchOS button in top toolbar or swipe down; macOS/tvOS button in main content view.
- Confirm before closing (button or gesture) if user content would be lost (e.g., iOS action sheet with save option).
- Title the modal with its task.
- Dismiss one modal before presenting another. Alerts may sit over modals; never more than one alert at once.

## Searching (HIG: `searching`)
- If search matters, give it a primary position (Notes: field in bottom toolbar; Photos/TV: dedicated tab).
- One clear location for app-wide search; local filter-style search OK for distinct sections.
- Show current scope (placeholder, scope bar, title).
- Offer recent searches and predictive suggestions (searchSuggestions(_:)).
- Mind privacy of history; if shown, provide a way to clear it.
- Index content for Spotlight with metadata; CSImportExtension for custom file types; Quick Look generator; prefer system open/save views.


## Settings (HIG: `settings`)
- Defaults should suit most people; minimize number of settings.
- Don't ask for what you can detect (controller, Dark Mode).
- Never duplicate systemwide settings (accessibility, scrolling, authentication).
- Custom settings area = general, infrequent options (window configuration, saving, key mappings, account).
- Task options (show/hide, reorder, filter) go in the screen they affect.
- Only the most rarely changed options go in the system Settings app; consider a button that opens it.
- Keyboard: Command-Comma opens settings; games often use Esc.
- macOS: Settings item in App menu (document options in File menu); no settings button in window toolbar. Window: noncustomizable, always-visible toolbar of panes with active button indicated; title = current pane, or "App Name Settings" if single pane; reopen last-viewed pane; dim minimize and maximize buttons.
- watchOS: no custom settings in system Settings; put few options at bottom of main view or in a More menu.

## Entering data (HIG: `entering-data`)
- Get data from system/permission instead of asking; prefill reasonable defaults.
- Label clearly ("Email") or prompt ("username@company.com").
- Secure field for sensitive data (SecureField; tvOS isSecureDigitEntry).
- Never prepopulate a password field.
- Prefer pickers/menus over typing; accept drag-and-drop and paste.
- Validate as entered, not after submit; use number formatters.
- Enable Next/Continue only after required data is entered.
- macOS (incl. iOS apps on Mac): expansion tooltip for truncated field text.

## Going full screen (HIG: `going-full-screen`)
- Offer for games, media, in-depth tasks. iPhone, iPad, Mac only (not tvOS, visionOS, watchOS).
- Adjust layout subtly; don't programmatically resize the window; same items.
- Keep essential controls available without exiting.
- Except games, allow revealing the Dock (iPadOS, macOS). Games may require an extra swipe (preferredScreenEdgesDeferringSystemGestures) or hideDock.
- Pause on switch-away; resume on return.
- Never exit full screen automatically.
- Hidden toolbars/navigation must be restorable by tap, swipe down, or pointer to top; keep essential controls visible.
- iOS/iPadOS: keep auto-hiding Home indicator (one swipe exits); use two-swipe only if accidental exits occur.
- macOS: use system full screen (handles camera housing; toggleFullScreen(_:)); games don't change display mode; let people choose (Enter Full Screen button, View menu, Control-Command-F); no custom window-mode menu.


## Multitasking (HIG: `multitasking`)
- Nearly every app must support it (exceptions: some games, visionOS Full Space). Not on watchOS.
- Always be ready to save and restore context. Pause attention-demanding activity on switch.
- Audio interruptions: pause indefinitely for primary (music, podcast, audiobook); duck or pause for short (GPS), then restore.
- Finish user-initiated tasks in background. Notify only for important/time-sensitive completions, not routine ones.
- iOS: FaceTime/video in Picture in Picture.
- iPadOS: full-screen or windowed; resizable windows, multiple windows per app; system window controls (tile, full screen, minimize, close). Apps don't control or learn the configuration; adapt to any size.
- macOS: multitasking is default.
- visionOS: don't alter window edge appearance; don't pause video when people look away; audio may duck if not Now Playing; closing Now Playing window pauses audio.


## Drag and drop (HIG: `drag-and-drop`)
- Same container = move; different container = copy; between apps = always copy. Choose the least destructive expectation.
- Support widely; always offer alternatives (menu commands); iOS accessibilityDragSourceDescriptors / accessibilityDropPointDescriptors.
- Multi-item drag where sensible; iPadOS can add items mid-drag (flocking) and must accept multiple simultaneous drops.
- Allow undo; if impossible, confirm before the drop or provide a reversal.
- Offer multiple representations, highest fidelity first (e.g., PDF, then lossless PNG, then JPEG).
- Spring loading: controls activate on drag-over (Mac: force click while holding; iPad: hover).
- Show a translucent drag image after about 3 points of movement, until drop.
- Highlight destination only if it accepts, only while over it, one at a time; else nothing or `circle.slash`.
- Failed drop: animate back to source or scale up and fade.
- Auto-scroll destination while dragging inside it.
- Accept the richest representation; extract only the relevant part.
- Option key held at drop = copy within same container (check at drop time).
- Slow transfer: progress and placeholder at drop location; show progress for actions triggered by drop.
- Keep source styling if both support it, else destination style.
- After drop, content stays selected in destination; deselect in source.
- macOS: drag to Finder in reopenable format (e.g., `.ics`) or clipping; drag background selection from inactive window without activating it; drag unselected items without altering it; badge with item count (update to accepted count); copy, drag link, disappearing item, not allowed pointers; select-and-drag in one motion. Touch-display Macs can drag by direct touch.
- visionOS: dropping into empty space opens the app (NSUserActivity).
- Not on tvOS, watchOS.

## File management (HIG: `file-management`)
- Provide New/Open via menus and shortcuts (iPadOS shows them on holding Command; macOS File menu) plus an Add (+) button.
- Custom file browser: allow navigating the whole file system.
- Autosave periodically and on close/switch; no required save action.
- Hide extensions by default, user-toggleable, consistent in open/save UI.
- Quick Look viewer for unsupported files; Quick Look generator for custom types.
- iOS/iPadOS 18+ document launcher (DocumentGroupLaunchScene): title card with app name, primary button (usually create) and secondary button; background clearly distinct from card/accessories (no complex imagery); accessories must not obscure name or buttons; animate sparingly.
- File provider extension: show only context-appropriate documents; let people choose export/move destination; no custom top toolbar.
- macOS: default file browser unless important reason; "open recent", filters, multi-select; rename Open button to task ("Insert"); new doc is "Untitled"; save view lets change name, format, location; accessory view OK; Finder Sync for badges/menus/toolbar buttons.
- macOS autosave off ("Ask to keep changes when closing documents"): dot on close button and Window menu entry; save dialog on close, quit, logout, restart. With autosave on, no dot. "Edited" title suffix allowed; remove on save.

## Undo and redo (HIG: `undo-and-redo`)
- Help predict (labels like "Undo Typing", "Redo Bold") and show the result (scroll to it).
- Unlimited multiple undo back to open/save; consider batch revert.
- Dedicated buttons only when necessary; standard symbols, in a toolbar.
- iOS/iPadOS: don't redefine three-finger swipe (left undo, right redo) or shake. Alert title auto-prefixes "Undo " / "Redo "; supply one or two words ("Undo Name", "Redo Address Change").
- macOS: top of Edit menu; Command-Z, Shift-Command-Z.
- Not on tvOS, watchOS.

## Managing accounts (HIG: `managing-accounts`)
- Require an account only if core functionality needs it; delay sign-in as long as possible; explain benefits in sign-in view.
- Use Sign in with Apple; otherwise (iOS, iPadOS, macOS, visionOS) prefer passkeys. If passwords, require two-factor.
- Name the method ("Sign In with Face ID", not "Sign In"); mention only methods available on the device (LABiometryType).
- No in-app biometric opt-in setting. Don't call account auth a "passcode".
- If you allow account creation, you must allow deletion (not just deactivation), initiated in-app or via a direct, easy-to-find link (not buried in Privacy Policy/ToS). Web and in-app flows equally simple. Sign in with Apple: revoke tokens.
- Scheduled deletion OK only with an immediate option too. Tell when it completes and notify when done.
- With IAP: explain that auto-renewable subscriptions keep billing via Apple until canceled; how to cancel/refund. Support deletion even if subscription wasn't bought in-app.
- TV provider: no sign-out when signed in at system level (or direct to Settings > TV Provider); never suggest privacy controls to sign out.
- tvOS: minimal input; prefer another device for sign-up/auth; don't ask profile every user switch.
- watchOS: Keychain via iCloud sync.

## Managing notifications (HIG: `managing-notifications`)
- Permission required before any notification.
- Interruption levels: Passive; Active (default); Time Sensitive; Critical (entitlement required).

| Level | Overrides scheduled delivery | Breaks Focus | Overrides Ring/Silent |
|---|---|---|---|
| Passive | No | No | No |
| Active | No | No | No |
| Time Sensitive | Yes | Yes | No |
| Critical | Yes | Yes | Yes |

- Represent urgency honestly. Time Sensitive only for events happening now or within an hour.
- Communication notifications (calls, messages) use SiriKit intents.
- No marketing notifications without explicit opt-in (alert/modal describing types, with opt in/out); never Time Sensitive for marketing; provide in-app settings screen to change the choice.
- watchOS mirrors iPhone settings; swipe left on a notification for per-notification options.

## Offering help (HIG: `offering-help`)
- Tie help to the current task; easy to dismiss. Inline view for 1–2 step tasks, tutorial for complex ones.
- Platform-correct terms (no "click" on iPhone, no "tap" for a Mac menu item); match the input device in use.
- Don't explain standard components.
- Tips (TipKit): popover (preserve flow), inline (keep surroundings visible), annotation-style (points to element), hint-style (not tied to UI). Only for features of 3 actions or fewer; 1–2 sentences; action-oriented; no promotion. Eligibility rules; cadence e.g. once every 24 hours. Filled symbol variant; don't duplicate a symbol already adjacent. Buttons may link to settings/more info.
- macOS/visionOS tooltips (help(_:)): describe only that control; start with a verb ("Restore default settings"); don't repeat control name; max about 60–75 characters; fragments, drop articles; sentence case; no ending punctuation on sentences unless app style requires; may vary by state.

## Charting data (HIG: `charting-data`)
- Chart to highlight important info; otherwise use a list/table.
- Keep simple; progressive disclosure for detail.
- Accessibility labels for values/components plus accessibility elements for interaction; a headline doesn't replace labels.
- Prefer common types (bar, line); teach novel ones.
- Add titles, subtitles, annotations, summary headline.
- Size to functionality; small glanceable versions can expand.
- Consistent type and style across similar charts; same dataset keeps chart type, colors, annotations, layout.

## Collaboration and sharing (HIG: `collaboration-and-sharing`)
- Share button in a convenient spot such as a toolbar (ShareLink).
- Support "send copy" in share sheet (CloudKit: pass file + collaboration object; custom: include file or plain text). Custom infrastructure also needs universal links.
- Succinct permission summaries ("Only invited people can edit", "Everyone can make changes"); few, grouped options.
- Show the system Collaboration button prominently once collaboration starts, next to Share.
- Collaboration popover: collaborators/communication (top), custom items (middle, essential only), manage button (bottom; default title "Manage Shared File").
- Consider Messages event notifications (SWHighlightEvent) with universal links.
- watchOS: ShareLink. Not on tvOS.

## Playing audio (HIG: `playing-audio`)
- Silent mode: only explicitly initiated audio plays (media, alarms, audio/video messaging); silence effects, clicks, soundtracks.
- Respect system volume; adjust only relative levels. Headphones: connect reroutes without interruption; disconnect pauses immediately.
- Permit rerouting; use system volume view (MPVolumeView).
- Don't stop others' audio needlessly. AVAudioSession categories:

| Category | Silence switch | Mixes | Background |
|---|---|---|---|
| Solo ambient | obeys | no | no |
| Ambient | obeys | yes | no |
| Playback | ignores | maybe | yes |
| Record | ignores | no | records |
| Play and record | ignores | maybe | records and plays |

- Respond to remote audio controls only when playing, in audio context, or connected via Bluetooth/AirPlay; never redefine them.
- Custom player controls only for unsupported commands.
- Flag temporary audio end (notifyOthersOnDeactivation). Auto-resume after interruption only if resumable (games may always resume). Don't unmute a mic without user's knowledge (iPad Smart Folio).
- tvOS: sound only when initiated. visionOS: prefer playing sound; design sounds for custom elements; vary repetitive sounds; never rely on sound alone.
- watchOS: 64 kbps HE-AAC; consider Now Playing view.

## Playing video (HIG: `playing-video`)
- Use system player; custom ones must mimic it.
- Default modes: aspect-fill (resizeAspectFill) for 2:1 through 2.40:1; fit (resizeAspect) for 4:3, 16:9 up to 2:1, and above 2.40:1.
- Keep original aspect ratio; never bake letterbox/pillarbox padding into video.
- Space toggles play/pause on every platform with a keyboard.
- Handle secondary audio so PiP and foreground don't mix.
- TV app: fade-to-black continuity, own black screen, straight into content (no splash/detail/intro); don't ask "resume?"; resume at previous end time; select/auto-switch profile. Loading >2 s: black screen with centered spinner, nothing else. On exit: detail view with resume (else list or main menu).
- tvOS: unobtrusive SDR translucent overlays; interactive overlays with minimum 0.5 s delay and clear dismissal.
- visionOS: don't auto-start fully immersive video; scrubbing thumbnails 160 px wide; don't expand inline player to fill window; don't occlude controls.
- watchOS: clips no longer than 30 s; H.264 High Profile, 160 kbps at up to 30 fps; full screen 208x260 px; 16:9 320x180 px; audio 64 kbps HE-AAC; don't scale; poster must represent content and not look like a control.

## Playing haptics (HIG: `playing-haptics`)
- Use system patterns per documented meaning; consistent cause and effect; match visual/audio intensity and sharpness; don't overuse; short, discrete haptics in apps; always optional; don't disrupt camera, gyroscope, mic.
- Custom (Core Haptics): transient vs continuous events; sharpness and intensity.
- iOS: notification, impact, selection (UIFeedbackGenerator); switches, sliders, pickers have built-ins.
- macOS (Force Touch/Magic Trackpad, drag or force click): Alignment, Level change, Generic (NSHapticFeedbackPerformer).
- watchOS (WKHapticType): Notification, Up, Down, Success, Failure, Retry, Start, Stop, Click (don't overuse/overlap). Digital Crown detents on Series 4+.
- Apple Pencil Pro: avoid continuous haptics.

## Printing (HIG: `printing`)
- macOS: Print in File menu; toolbar Print optional/customizable. iOS/iPadOS: toolbar button opening an action sheet.
- When printing impossible: dim (macOS menu), remove from action sheet (iOS); dim or hide custom buttons.
- Use system print view for range, copies, duplex.
- macOS: custom print panel category named uniquely (e.g., app name); page setup dialog for document-specific settings (don't reimplement orientation, reverse order); clarify option dependencies; disclosure control labeled "Advanced Options"; preview effects; store settings with document at least until closed.
- Not on tvOS, watchOS.

## Ratings and reviews (HIG: `ratings-and-reviews`)
- Ask only after demonstrated engagement; never at first launch or onboarding; at natural breaks, not mid-task.
- Allow at least a week or two between requests.
- Prefer system prompt (RequestReviewAction): max 3 displays per app per 365 days; users can opt out.
- Resetting summary rating on a release reduces rating count.

## Privacy (HIG: `privacy`)
- Request only data you need, as specific as possible, at the moment of use; not at launch unless required to function.
- Process on device where possible. Honor Hide My Email, Mail Privacy Protection.
- Permission needed for: personal data, user content, Bluetooth/home/Wi-Fi/local network, camera/mic, ARKit data (visionOS Full Space), advertising identifier.
- Purpose string: brief complete sentence, sentence case, active voice, ends with a period, says how/why. Good: "The app records during the night to detect snoring sounds." Bad: "Microphone access is needed for a better experience." / "Turn on microphone access."
- Pre-alert screen: exactly one button ("Continue"/"Next", never "Allow") leading to the system alert; no cancel/close or other actions (except legal consent).
- Tracking: system alert before any tracking data. Pre-screens may not offer incentives, imitate the alert, show its image, or annotate it (rejection). Legal-compliance consent screens allowed.
- Location button (iOS, iPadOS, watchOS; LocationButton, CLLocationButton): one-time access. Customizable only: system title ("Current Location", "Share My Current Location"), filled/outline glyph, colors, corner radius. Text must not truncate at any accessibility size or translation; low contrast/too much translucency can block access.
- Passkeys over passwords (else 2FA); biometrics; keychain; never plain-text secrets; no custom auth schemes.
- macOS: Developer ID outside store; sandbox required for Mac App Store; don't assume single signed-in user.
- visionOS: back camera gives blank input; remove camera features or offer import.

## Writing (HIG: `writing`)
- Consistent voice and term list; tone fits context. Plain, concise, jargon-free, not gendered.
- Most important info first; split multiple ideas.
- Verb labels ("Send", not "Let's do it!"); never "Click here".
- Pick title or sentence case per element type and apply consistently.
- Multistep flows: "Get Started", then consistently "Continue" or "Next", end with "Done".
- Possessives sparingly ("Favorites", not "Your Favorites"); consistent perspective; avoid "we" ("Unable to load content").
- Correct gesture verbs per device (tap vs click).
- Empty states: give next steps and a button/link; no crucial transient info.
- Errors: next to the problem, no blame, say how to fix ("Choose a password with at least 8 characters"), no "oops"/"uh-oh", no "Invalid name".
- Settings labels practical; describe only the on state; link directly to settings rather than describing location.
- Text fields: label all, hint/placeholder ("name@example.com"), errors beside field.


## Inclusion (HIG: `inclusion`)
- Address people as "you", not "the user"/"the player"; reserve "we/our" for the company (Writing advises avoiding "we").
- Define technical terms; no colloquialisms ("peanut gallery", "grandfathered in"); careful with humor.
- Avoid unnecessary gender ("Subscribers can post recipes..."); nongendered figures; let people customize avatars; if gender required, offer nonbinary, self-identify, decline to state.
- Diverse, non-stereotyped people, settings, families; no culture-specific security questions.
- People-first language about disability; no disability as negative metaphor; support VoiceOver, captions, Switch Control, Speak Screen.
- Internationalize; check color meaning per locale.

## Right to left (HIG: `right-to-left`)
- System frameworks flip automatically; mirror alignment otherwise.
- Paragraphs (3+ lines) align by their language; 1–2 line blocks by UI direction; list items all same alignment.
- Never reverse digits within a number; reverse numeral sequences that show progress/order.
- Flip progress controls and sliders (and end glyphs), back/next navigation; don't flip controls meaning a real direction.
- Arabic/Hebrew next to all-caps Latin: increase about 2 pt.
- Don't flip photos/artwork (make new versions if direction-dependent); reverse order of ordered images.
- Flip text/reading-direction and forward/back motion icons (e.g., speaker waves); don't flip logos, universal marks (checkmark), real-world objects (clock); keep slash and tool handedness; localize icons containing text.

## Branding (HIG: `branding`)
- Accent color sparingly: not broadly on controls; reserve for primary actions and status (unread badges, selected tab icon).
- Put brand color in the content layer, scrolling beneath Liquid Glass controls.
- Custom font OK for headlines/subheads if legible with Dynamic Type and Bold Text; system font for body/captions.
- Familiar components, placement, behavior; branding defers to content.
- No logo repeated through the app; no launch-screen branding; no Apple trademarks in name or images.
- Brand voice in writing.

