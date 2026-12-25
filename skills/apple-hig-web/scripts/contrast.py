# @file: contrast.py
# @desc: WCAG contrast ratio between colors
"""Print the contrast ratio of a text color on one or more backgrounds.

Usage: python3 contrast.py <text> <background> [<background>...] [--over <backdrop>]

Colors are #rgb, #rgba, #rrggbb, #rrggbbaa, rgb(60 60 67 / 0.6) or
rgba(60, 60, 67, 60%). A translucent text color is blended onto the background
first. A translucent background (a material, a fill) has no single ratio: it is
blended onto the --over backdrop if you give one, otherwise onto white and onto
black so you see both ends. 4.5 passes for text, 3.0 for 18px and up or bold.
Python 3.9 or later.
"""

from __future__ import annotations

import re
import sys

Rgba = tuple[float, float, float, float]
WHITE: Rgba = (1.0, 1.0, 1.0, 1.0)
BLACK: Rgba = (0.0, 0.0, 0.0, 1.0)
FUNCTIONAL = re.compile(r"rgba?\(\s*([^)]*?)\s*\)", re.IGNORECASE)


class ColorError(ValueError):
    pass


def unit(value: str, scale: float, color: str) -> float:
    try:
        number = float(value[:-1]) / 100 if value.endswith("%") else float(value) / scale
    except ValueError:
        raise ColorError(f"not a color: {color}") from None
    return min(max(number, 0.0), 1.0)


def parse(color: str) -> Rgba:
    text = color.strip()
    functional = FUNCTIONAL.fullmatch(text)
    if functional:
        parts = [part for part in re.split(r"[\s,/]+", functional.group(1)) if part]
        if len(parts) not in (3, 4):
            raise ColorError(f"not a color: {color}")
        red, green, blue = (unit(part, 255, color) for part in parts[:3])
        return red, green, blue, unit(parts[3], 1, color) if len(parts) == 4 else 1.0
    digits = text.lstrip("#")
    if len(digits) in (3, 4):
        digits = "".join(ch * 2 for ch in digits)
    if len(digits) not in (6, 8) or not re.fullmatch(r"[0-9a-fA-F]+", digits):
        raise ColorError(f"not a color: {color} (use #rrggbb, #rrggbbaa or rgb(r g b / a))")
    channels = [int(digits[i : i + 2], 16) / 255 for i in range(0, len(digits), 2)]
    return channels[0], channels[1], channels[2], channels[3] if len(channels) == 4 else 1.0


def blend(top: Rgba, bottom: Rgba) -> Rgba:
    alpha = top[3]
    red, green, blue = (top[i] * alpha + bottom[i] * (1 - alpha) for i in range(3))
    return red, green, blue, 1.0


def luminance(color: Rgba) -> float:
    def linear(channel: float) -> float:
        return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4

    return 0.2126 * linear(color[0]) + 0.7152 * linear(color[1]) + 0.0722 * linear(color[2])


def contrast(text: str, background: str, backdrop: str = "#ffffff") -> float:
    """Ratio of text on background, with the background blended onto backdrop if translucent."""
    surface = blend(parse(background), blend(parse(backdrop), WHITE))
    lighter, darker = sorted((luminance(blend(parse(text), surface)), luminance(surface)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def verdict(ratio: float) -> str:
    return "passes text" if ratio >= 4.5 else "large or bold text only" if ratio >= 3 else "fails"


def main(arguments: list[str]) -> int:
    backdrop = None
    if "--over" in arguments:
        position = arguments.index("--over")
        if position + 1 >= len(arguments):
            raise ColorError("--over needs a backdrop color")
        backdrop = arguments[position + 1]
        parse(backdrop)
        arguments = arguments[:position] + arguments[position + 2 :]
    if len(arguments) < 2:
        print(__doc__, file=sys.stderr)
        return 2
    text, backgrounds = arguments[0], arguments[1:]
    for background in backgrounds:
        if parse(background)[3] == 1.0:
            backdrops = [("", "#ffffff")]
        elif backdrop:
            backdrops = [(f" over {backdrop}", backdrop)]
        else:
            backdrops = [(" over white", "#ffffff"), (" over black", "#000000")]
        for label, under in backdrops:
            ratio = contrast(text, background, under)
            print(f"{text} on {background}{label}: {ratio:.2f}:1 ({verdict(ratio)})")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except ColorError as error:
        print(f"contrast: {error}", file=sys.stderr)
        sys.exit(2)
