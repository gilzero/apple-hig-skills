# Apple devices, Safari and Apple services on the web

Part one is this skill's guidance for making a web app behave well on Apple devices, based on long-standing Safari behavior; confirm newer APIs against current browser documentation. Part two is condensed from Apple's Human Interface Guidelines (2026 edition) for the Apple services that have web versions, and those rules are requirements where Apple provides the button or SDK.

Contents: Safe areas and the viewport · Text size and zoom · The keyboard · Touch behavior · Home Screen web apps · Icons and fonts you may and may not use · Web content inside a native app · iPhone Duo and other resizing · Mac Safari · What the web cannot do · Sign in with Apple · Apple Pay · Maps

## Safe areas and the viewport

- With `viewport-fit=cover`, pad fixed and edge-touching elements with `env(safe-area-inset-top|right|bottom|left)`: the Dynamic Island and status bar at the top, the home indicator at the bottom, the rounded corners and sensor housing at the sides in landscape.
- Backgrounds run to the edges; text and controls stay inside the safe area. A bottom bar is `bottom: max(12px, env(safe-area-inset-bottom))`, never a hard-coded 34px.
- Use `100dvh` for full-height layouts and `svh` when something must fit even with the browser chrome showing.
- Set `theme-color` for light and dark so the browser chrome matches the page.
- `overscroll-behavior: contain` on scrollable sheets and sidebars stops a scroll from chaining into the page behind. Do not disable the page's own rubber-banding.

## Text size and zoom

- `font: -apple-system-body` on the root makes Safari on iPhone and iPad follow the reader's Dynamic Type setting. Size everything else in `rem` or `em` so it follows. The other keywords (`-apple-system-headline`, `-apple-system-title1`, `-apple-system-footnote`, and so on) map to the remaining text styles.
- Elsewhere, `rem` follows the browser's default font size. Never set the root font size in px.
- Never block pinch zoom. Test at 200% text and at the largest Dynamic Type size: rows grow, side-by-side items stack, nothing is clipped or overlaps.
- `-webkit-text-size-adjust: 100%` stops Safari from inflating text in landscape while still allowing zoom.
- Body text 17px on touch (16px is the practical floor), 13px in a dense pointer-driven tool; nothing below 11px on touch or 10px with a pointer.

## The keyboard

- An input with a font size under 16px makes iOS Safari zoom the page on focus. Keep form controls at 16px or more.
- Choose the keyboard with `type`, `inputmode` (`numeric`, `decimal`, `tel`, `email`, `url`, `search`), `autocomplete` (so one-time codes, addresses and cards fill in) and `enterkeyhint` (`next`, `done`, `search`, `send`, `go`).
- Never prefill or disable paste on password fields; support passkeys and the password manager.
- The keyboard covers the bottom of the page without resizing the layout viewport. Keep the focused field and its submit button visible: scroll the field into view, and position a bottom bar from the `visualViewport` height if it must sit above the keyboard.
- Do not focus a field on load on touch devices unless typing is the only thing to do there.
- With a hardware keyboard, everything is reachable by Tab in a logical order, with a visible `:focus-visible` ring, Escape closing overlays and Return activating the default button. Do not take over browser shortcuts (Command-F, Command-L, Command-R, Command-W, Command-T).

## Touch behavior

- Hover does not exist on touch. Anything revealed on hover must also be visible or reachable by tap. Guard hover styles with `@media (hover: hover)` so they do not stick after a tap.
- Targets 44×44px with space between them. `touch-action: manipulation` on controls removes the double-tap zoom delay.
- Give instant pressed feedback with `:active`; replace the default gray flash (`-webkit-tap-highlight-color: transparent`) only if you draw your own.
- Do not break the system edge swipes for back and forward with full-width horizontal drag areas at the screen edge.
- Gestures you add (swipe to delete, pull to refresh, drag to reorder) follow the finger 1:1, can be cancelled midway, and always have a visible button alternative.
- Keep text selectable where people would copy it (addresses, codes, error messages); set `user-select: none` only on controls.
- Long press belongs to the system on links and images (preview, share, save). Do not replace that menu on ordinary content.

## Home Screen web apps

A site added to the Home Screen (or the Dock on Mac) runs in its own window with no browser controls.

- Provide a web app manifest with `name`, `short_name`, `display: standalone`, `start_url`, `background_color`, `theme_color` and icons, plus `<link rel="apple-touch-icon" href="/apple-touch-icon.png">` at 180×180.
- Where a manifest file is not possible (a single-file page), `<meta name="apple-mobile-web-app-capable" content="yes">` and `<meta name="apple-mobile-web-app-title" content="Name">` give the Home Screen behavior and name. This is browser behavior from memory, not HIG text; check current Safari documentation before relying on it.
- `apple-mobile-web-app-status-bar-style`: leave it at `default` unless the design runs content under the status bar, in which case `black-translucent` with `viewport-fit=cover` makes `safe-area-inset-top` the status bar height and the page must pad for it.
- The icon is a full-bleed opaque square. Do not round the corners, add transparency, a border, a shadow or a gloss: the system applies the mask and its own material. Keep the subject simple and centered, with no text and no screenshot.
- There is no back button, address bar or reload. Every screen needs its own way back, every flow its own way out, and external links should open in the browser, not strand the person inside the app window.
- The status bar overlays the top. Pad with the safe area and keep text legible beneath it.
- Restore state on launch: last section, scroll position, drafts. The app may be evicted from memory at any time.
- Show the first screen immediately. No splash, no logo animation, no blank wait: render the shell and fill in.
- Notifications need permission, requested from a button the person taps, after explaining what they will get. On iPhone and iPad, web push works only for a site added to the Home Screen. Never ask on first load, and never send marketing without a separate opt-in.
- Badge the icon only for unread items that matter.
- Detect standalone with `@media (display-mode: standalone)` to add what the browser chrome no longer provides, not to change the product.

## Icons and fonts you may and may not use

- The system font is available through `font-family: system-ui, -apple-system` on Apple devices, with `ui-rounded`, `ui-serif` (New York) and `ui-monospace`. This uses the installed font and is fine.
- Do not download and serve the San Francisco or New York font files as web fonts. Apple licenses them for designing and building apps for its platforms, not for redistribution on the web. On other operating systems `system-ui` resolves to that platform's own font, which is the correct, platform-appropriate result.
- SF Symbols are likewise licensed for apps on Apple platforms, and may never appear in logos or app icons. On the web use an open icon set with the same qualities (one consistent stroke weight matched to the text weight, filled variants for selected tabs, optically centered) or draw your own. Do not copy Apple's glyphs.
- The standard meanings still apply: a square with an up arrow shares, a magnifying glass searches, an ellipsis is More, a trash can deletes, a plus adds, a chevron goes back, an ✕ closes.
- Do not use Apple product images, the Apple logo, or lookalike system UI (a fake status bar, a fake iOS alert, a fake permission sheet). Apple's trademarks guidelines forbid the first two, and the third misleads people.

## Web content inside a native app (HIG: `web-views`)

- A web view inside an app should not behave like a browser. Provide back and forward only when the content spans several pages.
- Match the host app: system font, the app's accent color, both appearances, Dynamic Type through `-apple-system-body`, safe areas from the host.
- Drop anything that reads as web chrome: cookie-banner-style overlays where the app already has consent, a site header and footer, "open in app" banners.
- Do not use a web view to rebuild what a native control already does.

## iPhone Duo and other resizing (HIG: `designing-for-iphone-duo`)

The foldable iPhone has a compact outer display and a regular-width inner display, and its apps change size as it opens. On Apple platforms windows also resize in iPad windowing, Split View, Stage Manager and iPhone Mirroring.

- A page built on container queries and safe areas needs nothing special. Width changes while the page is running, so layout must follow live, keeping scroll position, selection and form input.
- No user-agent or device-model checks, no fixed widths, no layouts chosen from orientation.
- Give the wider state one more level of hierarchy (list and detail together) and do not rearrange what was already on screen.
- On the outer display the system moves bars to the side, so safe area insets can be asymmetric. Use all four `env()` insets, and do not assume left equals right.
- In grids prefer an even number of columns at widths where a fold may run through the middle, and keep important controls off the centerline. Web APIs for detecting the fold vary by browser; check current documentation before relying on one.

## Mac Safari

- Pointer and keyboard are primary: hover states, tooltips (`title` or a proper tooltip) on icon-only buttons, visible focus, shortcuts for frequent actions shown next to the menu item.
- Windows are any size. The page must work phone-narrow in a small window and use the width of a large one with more columns, not wider lines of text.
- A dense, tool-like web app can use the Mac scale (13px body, 28px controls) through the `hig-dense` class in `assets/hig.css`. Reading-oriented pages keep 16–17px.
- Respect the system accent color for native form controls (`accent-color: auto`) unless the brand color must show; never recolor focus rings to something low contrast.
- Nothing critical pinned to the bottom edge of the window.
- Macs with touch displays exist: touch there is occasional, so keep the pointer-sized layout, make sure nothing depends on hover alone, and let targets accept a slightly generous hit area.

## What the web cannot do

Say so plainly when asked for these, and offer the nearest honest substitute.

- True Liquid Glass. The system material refracts and reacts to light and motion; CSS gives blur, saturation, a highlight edge and a shadow. That is enough for its purpose, which is hierarchy: controls float, content shows through. Do not stack heavy filters chasing the look; they cost frames on scroll.
- Haptics on iPhone and iPad. There is no general vibration API in Safari. Never make feedback depend on it; use a visible state change and, where appropriate, sound the person can turn off.
- System components: the real share sheet is `navigator.share()`; real pickers are `<input type="date|time|color|file">`, `<select>`; real payment and sign-in are Apple's SDK buttons below. Prefer these over imitations.
- Widgets, Live Activities, the Dynamic Island, complications, Siri and App Shortcuts are native only.

## Sign in with Apple (HIG: `sign-in-with-apple`)
On the web use Sign in with Apple JS, which renders the approved button from attributes for color, border, type and corner radius. Offer it wherever you offer other third-party sign-in.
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
On the web use the Apple Pay JS SDK's `<apple-pay-button>` element with its `buttonstyle`, `type` and `locale` attributes; never draw the button yourself. Show it only when the device can pay.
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

## Maps (HIG: `maps`)
On the web this is MapKit JS or the Maps Embed API.
Platforms: all; web via MapKit JS / Maps Embed API.
- Keep interactive (zoom, pan). Default vs muted emphasis (muted when your data is rich). Offer search and category filters; distinct selection; cluster overlapping points.
- Don't permanently cover Apple logo/legal link: ~7 pt side, 10 pt vertical padding; fixed to map; 10 pt above a bottom card's lowest resting position. Not shown on maps under 200x100 px.
- Annotation glyph text 2-3 chars. Overlays: above roads (default) or above labels. Control contrast via stroke/shadow/blend.
- Place cards: automatic, callout (full/compact), caption ("Open in Apple Maps"), sheet. Full callout is popover on iPadOS/macOS, sheet on iOS. Keep location visible; avoid duplication; a card shown outside a map must include a map.
- Indoor: detail by zoom, floor picker with numbers, don't imitate Apple Maps, limit scrolling beyond venue, dim surroundings, consider transit links.
- watchOS: static snapshot, tap opens Maps; max 5 annotations; fits screen without scrolling; smallest region containing points.

