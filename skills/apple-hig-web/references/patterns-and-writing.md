# Patterns and writing

Condensed from Apple's Human Interface Guidelines (September–October 2026 edition). The HIG is written for native apps; read each rule for its intent and apply it with web mechanics. Sizes in points equal CSS px. Mentions of Swift APIs are kept only as pointers to the native behavior being described. For full wording run `python3 scripts/hig_page.py <slug>`.

Contents: Loading · Onboarding · Feedback · Modality · Searching · Settings · Entering data · Managing accounts · Offering help · Charting data · Charts · Writing · Inclusion · Right to left · Branding · Generative AI · Machine learning

Web notes: "launch" on the web is first paint, so render the shell and placeholders immediately and never show a splash or logo screen; "settings" means do not rebuild what the browser and OS already provide (zoom, appearance, motion); "tips" are inline hints or small popovers near the feature; for right-to-left use logical properties (`margin-inline`, `inset-inline-start`, `text-align: start`) and `dir="auto"` on user text so layout mirrors without extra CSS.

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

## Charts (HIG: `charts`)
- Swift Charts. Bars compare/sum; lines show trends; points show distribution/outliers; combine when clearer.
- Fixed axis range for meaningful bounds (battery 0–100%), dynamic otherwise. Bar charts often start at zero; don't force zero where it hides differences (heart rate). Familiar tick steps (0, 5, 10 not 1, 6, 11). Restrained grid lines.
- Descriptive titles; summarize the main message in text. Data is most prominent. Compact: maximize plot width; short Y labels.
- Don't require interaction for critical info. Small marks: make the whole plot area a scrub target. Support logical keyboard/Switch Control navigation (`accessibilityRespondsToUserInteraction(_:)`). Announce significant changes beyond animation (`UIAccessibility.Notification`, `NSAccessibility.Notification`).
- **Never rely on color alone** (add shapes/patterns); separate adjacent color areas.
- Accessibility: Audio Graphs with title and summary (else describe type, axes, bounds); labels include context plus value; no subjective words ("rapidly"); "June 6" not "6/6", "60 minutes" not "60m"; describe meaning, not colors; consistent axis order; **hide visible axis/tick labels from assistive tech**.
- Align leading edge with other views (Y axis may go trailing).
- watchOS: avoid complex interaction.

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


## Generative AI (HIG: `generative-ai`)
- Keep people in control: dismiss, revert, retry; handle sensitive content carefully; clearly identify where AI is used; never pass AI off as human; meet regional disclosure law.
- Don't infer personal/cultural traits; ask. Test with diverse users.
- Use only where value is clear; provide non-AI fallback when possible; app works when AI unavailable or declined.
- State capabilities and limits up front; offer curated/example prompts.
- Models: on-device for privacy, speed, offline; server when more power/context needed. Server: minimize data, say what is sent, stored, used for training.
- Permission before using personal or usage data; minimum data; clear opt-out; explicit permission for training/storage; stricter rules for kids apps.
- Foundation Models requires compatible device with Apple Intelligence on; models may be unavailable (network, battery).
- Warn that output may be wrong; avoid requesting facts without verified current data; no AI output where hallucination could harm.
- Confirm before significant, irreversible actions; avoid automating deletes or purchases. Follow usage policies and regulation.
- Offer Edit, Undo, Retry, Adjust near output; acknowledge adjustments.
- Blocked results: coach with a better phrasing or examples (e.g. "Unable to use that description").
- Test out-of-scope, vague, sensitive and adversarial prompts. Avoid reproducing copyrighted content.
- Design for latency (loading state or background). Specific progress text ("Summarizing key themes from your notes", not "Processing..."); plain-language errors with next step.
- Consider multiple distinct alternatives.
- Voluntary, non-interrupting feedback (thumbs up/down, detailed option). Keep model swappable; retest on model updates.

## Machine learning (HIG: `machine-learning`)
- Decide role: critical/complementary, private/public, proactive/reactive, visible/invisible, dynamic/static. Proactive and sensitive features need higher quality.
- Explicit feedback: only when necessary, voluntary; describe consequences ("Suggest less pop music"), avoid "dislike"; no icon-only options; act immediately and persist.
- Implicit feedback: protect data, disclose sharing and offer limits; keep room for exploration; multiple signals; withhold sensitive suggestions; favor recent; update on a cadence matching expectations; UI changes skew signals.
- Calibration: only if required; explain why; minimal data; once and early; show goal and progress; help when stalled without blaming; confirm success; cancellable anytime; editable/removable later.
- Mistakes: easy corrections, applied immediately and persisted; allow correcting corrections; prefer guided over freeform; never lean on corrections to excuse poor quality.
- Multiple options: diverse, not too many, ideally no scrolling; most likely first (optionally preselected); make differences clear.
- Confidence: don't show unless it tracks quality; prefer "Because you listen to pop music" or "high chance" over "97% match"; numbers only where expected (weather, sports, polls); give actionable advice; set a threshold below which proactive results are hidden.
- Attribution: factual ("Because you've read nonfiction", not "love"), balanced specificity, no jargon.
- Limitations: set expectations, placeholder hints, live guidance, offer alternatives instead of no results, explain causes, announce when fixed.
