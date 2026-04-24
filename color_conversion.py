"""
Convert colors between HEX, RGB, and HSB from the command line.
"""

from __future__ import annotations

import argparse
import json
import re
import sys


def parse_hex(value: str) -> tuple[int, int, int]:
    text = value.strip().lstrip("#")
    if not re.fullmatch(r"[0-9a-fA-F]{6}", text):
        raise ValueError("HEX input must be exactly 6 hexadecimal characters.")
    return int(text[0:2], 16), int(text[2:4], 16), int(text[4:6], 16)


def parse_rgb_text(value: str) -> tuple[int, int, int]:
    match = re.fullmatch(r"\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*", value)
    if not match:
        raise ValueError("RGB input must look like '255,0,128'.")
    rgb = tuple(int(match.group(index)) for index in range(1, 4))
    if any(channel < 0 or channel > 255 for channel in rgb):
        raise ValueError("RGB values must stay within 0..255.")
    return rgb


def parse_hsb_text(value: str) -> tuple[int, int, int]:
    match = re.fullmatch(r"\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*", value)
    if not match:
        raise ValueError("HSB input must look like '120,50,75'.")
    h, s, b = (int(match.group(index)) for index in range(1, 4))
    if not 0 <= h <= 360:
        raise ValueError("Hue must stay within 0..360.")
    if not 0 <= s <= 100 or not 0 <= b <= 100:
        raise ValueError("Saturation and brightness must stay within 0..100.")
    return h, s, b


def rgb_to_hex(r: int, g: int, b: int) -> str:
    return f"#{r:02X}{g:02X}{b:02X}"


def rgb_to_hsb(r: int, g: int, b: int) -> tuple[int, int, int]:
    r_f, g_f, b_f = r / 255.0, g / 255.0, b / 255.0
    c_max = max(r_f, g_f, b_f)
    c_min = min(r_f, g_f, b_f)
    delta = c_max - c_min
    brightness_pct = round(c_max * 100)

    if delta < 1e-9:
        return 0, 0, brightness_pct

    saturation_pct = round((delta / c_max) * 100)
    if c_max == r_f:
        hue = 60 * (((g_f - b_f) / delta) % 6)
    elif c_max == g_f:
        hue = 60 * (((b_f - r_f) / delta) + 2)
    else:
        hue = 60 * (((r_f - g_f) / delta) + 4)
    return round(hue) % 360, saturation_pct, brightness_pct


def hsb_to_rgb(h: int, s: int, b: int) -> tuple[int, int, int]:
    saturation = s / 100.0
    brightness = b / 100.0
    chroma = brightness * saturation
    hue_section = (h % 360) / 60.0
    x = chroma * (1 - abs((hue_section % 2) - 1))

    if 0 <= hue_section < 1:
        r1, g1, b1 = chroma, x, 0
    elif 1 <= hue_section < 2:
        r1, g1, b1 = x, chroma, 0
    elif 2 <= hue_section < 3:
        r1, g1, b1 = 0, chroma, x
    elif 3 <= hue_section < 4:
        r1, g1, b1 = 0, x, chroma
    elif 4 <= hue_section < 5:
        r1, g1, b1 = x, 0, chroma
    else:
        r1, g1, b1 = chroma, 0, x

    match = brightness - chroma
    return (
        round((r1 + match) * 255),
        round((g1 + match) * 255),
        round((b1 + match) * 255),
    )


def build_output(rgb: tuple[int, int, int]) -> dict[str, object]:
    hsb = rgb_to_hsb(*rgb)
    return {
        "rgb": {"r": rgb[0], "g": rgb[1], "b": rgb[2]},
        "hex": rgb_to_hex(*rgb),
        "hsb": {"h": hsb[0], "s": hsb[1], "b": hsb[2]},
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Convert colors between HEX, RGB, and HSB.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--hex", dest="hex_value", help="HEX color, for example #FF00AA")
    group.add_argument("--rgb", dest="rgb_value", help="RGB triplet, for example 255,0,170")
    group.add_argument("--hsb", dest="hsb_value", help="HSB triplet, for example 320,100,100")
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    try:
        if args.hex_value:
            rgb = parse_hex(args.hex_value)
        elif args.rgb_value:
            rgb = parse_rgb_text(args.rgb_value)
        else:
            rgb = hsb_to_rgb(*parse_hsb_text(args.hsb_value))

        print(json.dumps(build_output(rgb), indent=2))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
