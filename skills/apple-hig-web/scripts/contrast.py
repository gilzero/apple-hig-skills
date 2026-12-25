# @file: contrast.py
# @desc: WCAG contrast ratio between colors
"""Print the contrast ratio of a text color on one or more backgrounds.

Usage: python3 contrast.py <text> <background> [<background>...]
Colors are #rgb, #rrggbb or #rrggbbaa. A translucent text color is blended
onto each background first. 4.5 passes for text, 3.0 for 18px and up or bold.
"""

import sys


def parse(color: str) -> tuple[float, float, float, float]:
    digits = color.lstrip("#")
    if len(digits) == 3:
        digits = "".join(ch * 2 for ch in digits)
    if len(digits) not in (6, 8):
        raise ValueError(f"not a hex color: {color}")
    channels = [int(digits[i : i + 2], 16) / 255 for i in range(0, len(digits), 2)]
    red, green, blue = channels[:3]
    alpha = channels[3] if len(channels) == 4 else 1.0
    return red, green, blue, alpha


def luminance(red: float, green: float, blue: float) -> float:
    def linear(channel: float) -> float:
        return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4

    return 0.2126 * linear(red) + 0.7152 * linear(green) + 0.0722 * linear(blue)


def contrast(text: str, background: str) -> float:
    tr, tg, tb, alpha = parse(text)
    br, bg, bb, _ = parse(background)
    blended = (tr * alpha + br * (1 - alpha), tg * alpha + bg * (1 - alpha), tb * alpha + bb * (1 - alpha))
    lighter, darker = sorted((luminance(*blended), luminance(br, bg, bb)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def main(arguments: list[str]) -> int:
    if len(arguments) < 2:
        print(__doc__, file=sys.stderr)
        return 2
    text, backgrounds = arguments[0], arguments[1:]
    for background in backgrounds:
        ratio = contrast(text, background)
        verdict = "passes text" if ratio >= 4.5 else "large or bold text only" if ratio >= 3 else "fails"
        print(f"{text} on {background}: {ratio:.2f}:1 ({verdict})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
