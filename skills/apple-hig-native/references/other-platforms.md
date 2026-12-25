# Games, tvOS and visionOS in brief

Condensed from Apple's Human Interface Guidelines (September–October 2026 edition). Numbers are in points unless marked px. If a rule here looks surprising or you need the full wording, read the live page with `python3 scripts/hig_page.py <slug>`. This skill centers on iPhone, iPad, Mac and Watch; for a tvOS or visionOS app read the live pages listed by `hig_page.py list`.

Contents: Designing for games · Designing for tvOS · Designing for visionOS · Top Shelf · Lockups · Digit entry views · Ornaments

## Designing for games (HIG: `designing-for-games`)
- Playable on install with initial download of 30 minutes or less; rest in background; good defaults; teach through play; request permissions in context; delay rating prompts.
- Text default/min pt: iOS/iPadOS 17/11; macOS 13/10; tvOS 29/23; visionOS 17/12; watchOS 16/12.
- Button default/min pt: iOS/iPadOS 44/28; macOS 28/20; tvOS 66/56; visionOS 60/28; watchOS 44/28.
- Safe areas; menus adapt to 16:10, 19.5:9, 4:3 and both orientations; dynamic layouts; full screen; resolution-independent art.
- Support default input (touch; Mac keyboard/pointer; TV remote); controllers on all but watchOS, always with alternatives; touch controls on iOS/iPadOS.
- Don't rely on color; subtitles; customizable type, mapping, motion, sound; inclusive avatars; no stereotypes. Game Center, GameSave, Core Haptics, Spatial Audio.

## Designing for tvOS (HIG: `designing-for-tvos`)
- Viewed from 8 feet or more; remote, controller, voice, other devices; long sessions, PiP.
- Fluid Siri Remote gestures; embrace focus system; edge-to-edge artwork, subtle motion; easy infrequent sign-in, shared sign-in, auto profile switching. Integrate TV app, SharePlay, Top Shelf, TV provider accounts.

## Designing for visionOS (HIG: `designing-for-visionos`)
- Apps launch in Shared Space; Full Space optional; use minimum immersion each moment needs.
- Windows for UI-centric tasks; input is eyes plus indirect gestures, also direct touch.
- Comfort: content within field of view, head-relative; no overwhelming/fast motion or missing stationary reference; support hands resting; don't require prolonged or distant direct gestures; don't encourage movement in full immersion.
- Safety: not for use while driving or near hazards; ages 13+.

## Top Shelf (HIG: `top-shelf`)
tvOS only.
- Feature new, personalized content; avoid ads; consider showing prices only on interest; avoid promoting already watched/bought content. Prefer dynamic, layered images.
- Static fallback required if no full-screen content: 2320x720 pt (4640x1440 @2x), flipped/blurred to fill 1920 width 16:9; must not look interactive.
- Layouts: carousel actions (title, optional subtitle; Play and More Info buttons), carousel details (title plus metadata, attribution like "Featured on My App"), sectioned content row (fill full width, at least one label), scrolling inset banner (3-8 images, text baked into image and added to accessibility label).
- Sizes actual / focused-safe / unfocused: poster 404x608 / 380x570 / 333x570; square 608 / 570 / 500; 16:9 908x512 / 852x479 / 782x440; banner 1940x692 / 1740x620 / 1740x560. Mixed rows scale to the tallest.

## Lockups (HIG: `lockups`)
- Header + content + footer expanding on focus: cards, caption buttons, monograms (prefer photos to initials), posters (titles on focus). Leave room for focus growth; consistent sizes per row. `TVLockupView`.

## Digit entry views (HIG: `digit-entry-views`)
- Full-screen PIN entry; title and prompt explaining why; secure digit fields (asterisks) for sensitive data.
- Not supported in iOS, iPadOS, macOS, visionOS, watchOS.

## Ornaments (HIG: `ornaments`)
- Floating controls attached to a window edge. Usually keep visible; limit count; width no wider than the window; borderless buttons; use system toolbars/tab bars rather than custom ornaments.
