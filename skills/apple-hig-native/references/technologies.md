# Apple technologies

Condensed from Apple's Human Interface Guidelines (September–October 2026 edition). Numbers are in points unless marked px. If a rule here looks surprising or you need the full wording, read the live page with `python3 scripts/hig_page.py <slug>`. Several of these have rules App Review enforces (button artwork, wording, required screens), so follow them literally.

Contents: Sign in with Apple · Apple Pay · Apple In-App Purchase · Generative AI · Machine learning · iCloud · Wallet · HealthKit · Maps · SharePlay · VoiceOver

## Sign in with Apple (HIG: `sign-in-with-apple`)
All platforms plus web and non-Apple platforms.
Flow
- Ask only in exchange for value; explain benefit; delay as long as possible.
- If an account is required, explain and set it up before offering sign-in options.
- Offer linking to existing accounts (e.g. matching email, settings).
- Commerce: after purchase; with Apple Pay, offer account on confirmation page and don't re-ask name/email.
- Welcome immediately; don't ask nonrequired info. Show "Using Sign in with Apple" in settings.
Data
- Label extra data as required or optional with reason. Don't ask for a password (unless they stopped using Sign in with Apple). Never ask for a personal email when a private relay was given (show relay address, point to Settings > Apple Account > Password & Security > Apps using Apple Account, or use order number/phone). Optional data later; refusal must not block features. Show the data you collect.
Buttons
- Prominent: no smaller than other sign-in buttons, visible without scrolling.
- System button (`ASAuthorizationAppleIDButton`; watchOS `WKInterfaceAuthorizationAppleIDButton`; web JS) preferred: approved look, localization, VoiceOver.
- watchOS title: "Sign in" only. Other platforms: system variants (Sign in / Sign up / Continue with Apple).
- Styles: white (all, on dark); white with outline (iOS, macOS, web; on light; not on dark/saturated); black (all, on light; not on dark). watchOS black renders as system dark gray.
- Corner radius adjustable (iOS, macOS, web): square to capsule; match other buttons.
- Minimum 140x30 pt; margin 1/10 of height (system and custom).
Custom button (iOS, macOS, web; reviewed by App Review)
- Titles only: "Sign in with Apple", "Sign up with Apple", "Continue with Apple". Logo plus text is rectangular; logo-only circle or rectangle. Logo and title both black or both white; background black or white (subtle texture/gradient OK). Changeable: font, weight, size, all caps, radius, stroke, shadow.
- Use only downloaded Apple artwork; logo file height = button height; no cropping, no added vertical padding; never the logo alone as a button.
- Title font size 43% of button height (height = 233% of font size). Default height 44 pt recommended on iOS; PNG only at 44 pt. Title-to-right-edge margin at least 8% of width. Logo may be inset to align with other logos.
- Logo-only: 1:1, no horizontal padding, mask to change shape; PNG only at 44x44.

## Apple Pay (HIG: `apple-pay`)
- Offer wherever supported; hide where not. If you detect an active card, Apple Pay must be a primary option everywhere you use the API, not a separate flow.
- Apple Pay buttons only start payment or setup. Custom start button must not show "Apple Pay" or logo (then mention acceptance via mark or text on same page). The mark is never a button.
- Don't hide or disable the button; validate on tap and explain (highlight, navigate to the field).
- Web: privacy statement and Acceptable Use required; list in semantic markup; don't open new windows.
Checkout
- Present first, larger, or separated by a line. Product-page buttons buy only that item (remove from cart after). Express checkout for carts. Coupons enterable on sheet.
- Gather options, optional notes, multiple shipping destinations, pickup location before the sheet. Prefer Apple Pay contact data. No account required before purchase. Report errors in sheet; show a confirmation page ("1234 (Apple Pay)" / "Paid with Apple Pay").
- Request only essential data. Line items for charges, discounts, recurring, donations; not product itemization; keep to one line. Total line "Pay [Business_Name]" (statement name); intermediaries "Pay [End_Merchant (via Your_Business)]". Unknown totals: explain, "Amount Pending". No extra spinners.
- Error messages: noun phrases, sentence case, no ending punctuation, 128 chars or fewer, specific. Accept Zip+4 and varied phone formats. On interruption cancel the in-progress payment.
- Subscriptions: disclose frequency/terms first; trial lines show trial price, regular price, first billing date; total shows amount charged now; show sheet on changes only when cost rises; billing agreement field concise or blank.
- Donations (approved nonprofits): donation line item; preset amounts plus Other Amount.
- Website icon 60x60 pt (120 px @2x, 180 px @3x).
Buttons
- Always API-generated (`PKPaymentButtonType`, `PKPaymentButtonStyle`, `WKInterfacePaymentButton`, web); never custom replicas. Set Up Apple Pay button goes in settings, profile or interstitial.
- Types include Pay plain, Buy, Check Out, Continue, Book, Donate, Subscribe, Reload, Add Money, Top Up, Order, Rent, Support, Contribute, Tip, Set Up (match your flow's wording).
- Styles: automatic, black (light bg), white outline (light, low contrast), white (dark).
- No smaller than other payment buttons; visible without scrolling; right of Add to Cart side by side, above it when stacked; radius matches others.
- Min: Apple Pay 100x30 pt; "Book with Apple Pay" 140x30 pt; margin 1/10 height (other variants' values not in text source). Too small: system swaps to plain button (not for Set Up).
- Mark: Apple artwork, change height only (at least as tall as other brand marks); clear space 1/10 height; no effects, rotation, animation.
- Text: "Apple Pay" exactly, never plural/possessive/translated; no Apple logo for "Apple"; ® on first body mention in US, not at checkout selection. Text-only selection label only if all options are text-only.

## Apple In-App Purchase (HIG: `apple-in-app-purchase`)
- Types: consumable, non-consumable, auto-renewable subscription, non-renewing subscription. Very large catalogs: Advanced Commerce API.
- Let people try first; store styled like app; short product names that don't wrap; always show total billing price; hide or explain store when `canMakePayments` is false; never modify or replicate the system confirmation sheet.
- Family Sharing (up to five additional members): mention prominently; customize copy for family members.
- Help/refunds: optional custom help screen with refund button visible without scrolling or extra screens; label "Refund" or "Request a Refund"; identify purchases (image, name, description, date); don't characterize Apple's refund policy.
- Subscriptions: explain benefits at onboarding; range of tiers/durations; free taste (freemium, metered, trial); don't upsell current subscribers; offer sign-in.
- Sign-up screen must include: name, duration, content per period; localized billing amount; sign-in/restore for existing; Terms and Privacy links. Full billing amount most prominent, per-month breakdowns subordinate. State trial length and the auto-charge afterward. Introductory offers: price, duration, standard price. Also offer sign-up in settings. tvOS: authenticate on another device.
- Offer codes (iOS, iPadOS): one-time or custom (alphanumeric ASCII only); explain redemption URL or in-app redemption; custom "Redeem Code" button only launches system flow; optional promo image (else app icon); welcome redeemers.
- Management: show renewal date; prefer `showManageSubscriptions(in:)`; retention/win-back offers OK; cancellation must always be easy.
- watchOS: same required information; describe differences from other versions; modal sheet with Close (or custom flow with Close/Cancel); options as separate labeled buttons or list plus button.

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

## iCloud (HIG: `icloud`)
- Work automatically; if offering a choice, all-or-nothing on first launch; don't ask per document.
- Keep content current; for large files let people control downloads and flag newer versions; subtle progress if over a few seconds.
- Store user-created content only, not regenerable resources; mind the Documents folder (backed up).
- No alert when iCloud unavailable; optionally note unobtrusively.
- Sync app state and appropriate settings.
- Confirm before deletion (removes from all devices). Auto-resolve conflicts, else unobtrusive early chooser. Include iCloud content in search. Games: GameSave.

## Wallet (HIG: `wallet`)
- Offer to add passes at the moment created; background add after one-time authorization; suggest web-made passes once (don't ask again); add groups at once; "Add to Apple Wallet" button (`PKAddPassButton`) near pass info; "View in Wallet" link; set expiry/relevant date/voided; permission before deleting; provide relevance; keep updated.
- Change messages only for time-critical updates, never marketing.
- Styles: boarding (semantic tags for airline), coupon, event ticket (poster needs semantic tags), store card, poster generic, generic. Also include pass fields with semantic tags for older iOS.
- Uncluttered front, key info in header; contrast; device-neutral copy (no "Slide to view"); no essential info in elements missing on Watch; no padding in images; no text or barcodes baked into images; PNG @2x/@3x, small; provide icon.
- Image pt: logo 50-160 w x 50 h; primaryLogo 30-126 x 30; secondaryLogo 12-135 x 12; icon 38x38 (system rounds); strip 375x144; thumbnail 60-90 x 90 (round corners yourself); background 343x503; poster artwork 358x448 (bottom covered by material strip); footer 268x15 (airline only).
- watchOS: carousel; crops strip and possibly image whitespace.
- Orders: auto-add after Apple Pay (`PKPaymentOrderDetails`, `ApplePayPaymentOrderDetails`); "Track with Apple Wallet" button (`AddOrderToWalletButton`, iOS 17+); available immediately; keep status current; logo and product images 300x300 PNG/JPEG, nontransparent, no lifestyle shots; merchant website link at minimum; universal link to manage; use `shipped` if no carrier detail; be explicit on Issue/Canceled; no duplicate notifications.
- Verify with Wallet (iOS 16+): show only if supported, with fallback; ask at the moment needed, not at signup; purpose string one sentence, sentence case, active voice, period; request minimum (age threshold, not birth date); state retention. System button: white on black, optional outline, adjustable radius.

## HealthKit (HIG: `healthkit`)
Platforms: iOS, iPadOS, watchOS.
- Don't request health data without health/fitness functionality. Privacy policy URL required.
- Request at the moment of need, every time access is needed; add clear purpose text to the system sheet; don't replicate it with custom screens.
- Manage sharing only via Settings > Privacy; no parallel in-app toggles.
- Activity ring rules as above.
- Apple Health icon: Apple artwork only, name "Apple Health" nearby, no smaller than other app icons, not a button, no masking/effects, clear space 1/10 height, not inline in text; no Health app screenshots.
- Say "Apple Health" or "the Apple Health app"; never "HealthKit" in user-facing text.

## Maps (HIG: `maps`)
Platforms: all; web via MapKit JS / Maps Embed API.
- Keep interactive (zoom, pan). Default vs muted emphasis (muted when your data is rich). Offer search and category filters; distinct selection; cluster overlapping points.
- Don't permanently cover Apple logo/legal link: ~7 pt side, 10 pt vertical padding; fixed to map; 10 pt above a bottom card's lowest resting position. Not shown on maps under 200x100 px.
- Annotation glyph text 2-3 chars. Overlays: above roads (default) or above labels. Control contrast via stroke/shadow/blend.
- Place cards: automatic, callout (full/compact), caption ("Open in Apple Maps"), sheet. Full callout is popover on iPadOS/macOS, sheet on iOS. Keep location visible; avoid duplication; a card shown outside a map must include a map.
- Indoor: detail by zoom, floor picker with numbers, don't imitate Apple Maps, limit scrolling beyond venue, dim surroundings, consider transit links.
- watchOS: static snapshot, tap opens Maps; max 5 annotations; fits screen without scrolling; smallest region containing points.

## SharePlay (HIG: `shareplay`)
- Real-time activities; offer save/share for async. Each participant needs own purchase/subscription.
- Clear start (button with SharePlay symbol, share sheet); join with minimal friction, deferring setup; concise invitation description; show who did what.
- "SharePlay" as noun or verb; no adjectives ("virtual", "spatial"); never "SharePlayed/SharePlays/SharePlaying".
- iOS/iPadOS/macOS: support Picture in Picture / background window for video.
- visionOS: prefer starting from a window; don't offer takeover of single-user objects; last change wins; keep views synced; ask before immersion changes interrupt mid-task; per-person volume/subtitles; easy rejoin; support non-spatial-Persona participants. Templates: side-by-side (viewing), surround (tabletop), conversational (background task); tie changes to explicit actions, fade. Custom: up to 5 spatial Personas (define all seats up front), at least 1 m apart, balanced fill order, roles independent of seats.

## VoiceOver (HIG: `voiceover`)
Page new 2025-03-07. All platforms (and Unity via plug-ins).
- Labels for all key elements, including custom; keep current.
- Describe meaningful images (only what the image adds); hide decorative ones.
- Charts need concise descriptions and accessible interactions.
- Unique page titles and accurate headings; define grouping and order (image with its caption); post notifications on visible layout changes (`AccessibilityNotification`); support rotor.
- visionOS: custom gestures get no hand input under VoiceOver unless Direct Gesture mode is on.
