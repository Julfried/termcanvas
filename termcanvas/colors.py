"""Internal conversion from named colors to ANSI styles."""

from .terminal import ESC

COLORS = {
    "gray": 90,
    "red": 31,
    "green": 32,
    "yellow": 33,
    "blue": 34,
    "magenta": 35,
    "cyan": 36,
    "white": 37,
    "slate": (111, 134, 162),
    "navy": (38, 52, 73),
    "charcoal": (20, 27, 38),
    "aqua": (156, 245, 245),
    "teal": (18, 92, 99),
    "gold": (255, 223, 136),
    "brown": (91, 63, 25),
    "lilac": (226, 191, 253),
    "plum": (82, 48, 98),
    "mint": (170, 248, 189),
    "forest": (28, 82, 52),
    "coral": (255, 175, 163),
    "burgundy": (103, 41, 51),
}


def character_style(character: str, colors: str) -> str:
    """Build a style from 'foreground' or 'foreground on background'."""
    foreground, separator, background = colors.partition(" on ")
    codes = [_color_code(foreground, character, background=False)]
    if separator:
        codes.append(_color_code(background, character, background=True))
    return f"{ESC}[{';'.join(codes)}m"


def _color_code(name: str, character: str, *, background: bool) -> str:
    if name not in COLORS:
        raise ValueError(f"Unknown color {name!r} for character {character!r}.")
    color = COLORS[name]
    if isinstance(color, int):
        return str(color + 10 if background else color)
    red, green, blue = color
    prefix = 48 if background else 38
    return f"{prefix};2;{red};{green};{blue}"
