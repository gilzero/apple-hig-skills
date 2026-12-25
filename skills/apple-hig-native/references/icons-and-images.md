# Icons, app icons, SF Symbols, images

Condensed from Apple's Human Interface Guidelines (September–October 2026 edition). Numbers are in points unless marked px. If a rule here looks surprising or you need the full wording, read the live page with `python3 scripts/hig_page.py <slug>`.

Contents: Icons · App icons · SF Symbols · Images

## Icons (HIG: `icons`)
- Simple, familiar metaphors; consistent size, detail, stroke weight, perspective; match adjacent text weight; optically center (padding in asset).
- No separate selected state for standard toolbars, tab bars, buttons.
- Vector (PDF, SVG) for custom icons; accessibility labels; gender-neutral figures; text only if essential (localize; provide RTL flip for text-like glyphs). No Apple hardware replicas (use Apple resources/SF Symbols).
- Standard symbols: Cut `scissors`; Copy `document.on.document`; Paste `document.on.clipboard`; Done `checkmark`; Cancel/Deselect `xmark`; Delete `trash`; Undo `arrow.uturn.backward`; Redo `arrow.uturn.forward`; Compose `square.and.pencil`; Duplicate `plus.square.on.square`; Rename `pencil`; Move to `folder`; Attach `paperclip`; Add `plus`; More `ellipsis`; Select `checkmark.circle`; Superscript/Subscript `textformat.superscript`/`textformat.subscript`; `bold`, `italic`, `underline`; Align `text.alignleft`, `text.aligncenter`, `text.justify`, `text.alignright`; Search `magnifyingglass`; Find `text.page.badge.magnifyingglass`; Filter `line.3.horizontal.decrease`; Share `square.and.arrow.up`; Print `printer`; Account `person.crop.circle`; Like/Dislike `hand.thumbsup`/`hand.thumbsdown`; Front/Back `square.3.layers.3d.top.filled`/`...bottom.filled`; Forward/Backward `square.2.layers.3d.top.filled`/`...bottom.filled`; `alarm`; `archivebox`; `calendar`.
- macOS document icons: folded top-right corner; keep that corner clear. Background fill sizes 512, 256, 128, 32, 16 px @1x and @2x. Center image = half the canvas: 256, 128, 32, 16 px @1x/@2x; about 10% margin (80% occupancy). Simplify small sizes (down to 16x16). Optional short term replaces extension (auto-capitalized).


## App icons (HIG: `app-icons`)
- Layered: background + foreground layer(s); system applies Liquid Glass (specular highlights, refraction, translucency).
- Compose iOS/iPadOS/macOS/watchOS icons in Icon Composer (`Icon Composer` file) or provide flat PNG (system splits into two layers; glass applied only to large simple shapes, not text/thin lines). tvOS: 2–5 layers; visionOS: background + 1–2 layers, both as Xcode image stacks.
- Don't pre-mask; supply square layers (rectangular for tvOS); center content (especially circular).
- Crisp foreground edges (no feathering); vary opacity; full-bleed opaque imported backgrounds; solid/gradient preferred; vector layers, outlined text; PNG for raster/mesh gradients.
- Don't add your own highlights, shadows, bevels, blurs, glows.
- Simple, few shapes; consistent across platforms; illustrations not photos; no UI screenshots/components, Apple hardware, thin lines, sharp corners; text only if essential (no "Watch", "Play", "New", "For visionOS").
- Appearances (iOS/iPadOS/macOS): default, dark, clear light, clear dark, tinted light, tinted dark; system generates missing ones; same core features in all; dark derived from light, not overly bright.
- Alternate icons (iOS, iPadOS, tvOS, compatible visionOS apps): need own dark/clear/tinted variants, app review.
- watchOS: no black background. tvOS: safe zone. visionOS: no hole/concave shapes in background.

| Platform | Layout | Mask | Size |
|---|---|---|---|
| iOS, iPadOS, macOS | square | rounded rectangle | 1024x1024 px |
| tvOS | landscape | rounded rectangle | 800x480 px |
| visionOS | square | circle | 1024x1024 px |
| watchOS | square | circle | 1088x1088 px |

- Color spaces: sRGB, Gray Gamma 2.2, Display P3 (not visionOS).
- New: Oct 28, 2026 icon format options; Jun 8, 2026 Liquid Glass refinement; Jun 9, 2025 layered icons.

## SF Symbols (HIG: `sf-symbols`)
- Never use SF Symbols (or confusingly similar art) in app icons, logos, trademarks. Newer symbols/features don't exist on older OSes.
- Rendering modes: monochrome, hierarchical, palette, multicolor; use system colors; check legibility.
- Gradients (SF Symbols 7+): single source color, best at large sizes.
- Variable color shows change (0–100%), not depth (use hierarchical).
- 9 weights (ultralight to black); 3 scales (small, medium default, large).
- Outline for toolbars/lists; fill for iOS tab bars, swipe actions, selection; slash = unavailable. Containers usually choose variant automatically.
- Animations: Appear, Disappear, Bounce (once), Scale (persists), Pulse, Variable color, Replace (down-up, up-up, off-up; Magic Replace default for related shapes), Wiggle, Breathe, Rotate, Draw On/Off (SF Symbols 7). Purposeful, not excessive.
- Custom: start from template; consistent weight/alignment; negative side margins for badges; draw whole shapes with erase layers; use component library for badges/enclosures; accessibility labels; don't replicate or customize Apple product symbols.


## Images (HIG: `images`)
- Scale factors: iPadOS, watchOS @2x; iOS @2x and @3x; visionOS @2x or higher; macOS, tvOS @1x and @2x.
- Design at 1x with whole-value control points; asset catalog suffixes @1x/@2x/@3x.
- Formats: de-interlaced PNG (raster); 8-bit palette PNG if 24-bit not needed; JPEG/HEIC photos; stereo HEIC spatial; PDF/SVG flat art.
- Include color profiles; test on real devices.
- tvOS: layered images 2–5 layers (required for app icon), opaque background, text in front, safe zone, preview on TV.
- visionOS: vector preferred; rasters above @2x need high-quality filtering (watch above @6x); spatial photos standalone, feathered glass behind text.
- watchOS: avoid transparency except template images; autoscaling PDF designed for 40mm/42mm at 2x; scales 38mm 90%, 40mm 100%, 41mm 106%, 42mm 100%, 44mm 110%, 45mm 119%, 49mm 119%.

