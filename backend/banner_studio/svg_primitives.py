from __future__ import annotations

import math
from html import escape

from banner_studio.models import ChipConfig

FONT_FAMILY = (
    "Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif"
)


def text(value: str) -> str:
    """Escape text nodes while keeping quotes readable inside SVG labels."""
    return escape(value, quote=False)


def attr(value: str) -> str:
    """Escape a value that will be injected inside an SVG attribute."""
    return escape(value, quote=True)


def scale_path(points: list[tuple[float, float]], width: int, height: int) -> str:
    """Scale path points from the canonical 1280x360 canvas to the target canvas."""
    sx = width / 1280
    sy = height / 360
    return " ".join(f"{x * sx:.1f},{y * sy:.1f}" for x, y in points)


def fit_font_size(value: str, desired: int, max_width: int, minimum: int) -> int:
    """Return the largest safe font size for a single-line text block."""
    if not value:
        return desired
    estimated = estimated_text_width(value, desired)
    if estimated <= max_width:
        return desired
    return max(minimum, math.floor(desired * max_width / max(estimated, 1)))


def estimated_text_width(value: str, size: int) -> int:
    """Estimate rendered text width without depending on a browser layout engine."""
    widths = {
        " ": 0.34,
        ".": 0.28,
        ",": 0.28,
        ":": 0.3,
        ";": 0.3,
        "-": 0.38,
        "_": 0.55,
        "/": 0.42,
        "\\": 0.42,
        "|": 0.28,
        "i": 0.28,
        "j": 0.32,
        "l": 0.3,
        "I": 0.34,
        "f": 0.36,
        "r": 0.4,
        "t": 0.44,
        "m": 0.92,
        "w": 0.88,
        "M": 0.94,
        "W": 0.98,
        "@": 0.92,
        "#": 0.78,
        "%": 0.86,
    }
    total = sum(widths.get(char, 0.62 if char.islower() else 0.68) for char in value)
    return math.ceil(total * size)


def chip_height(size: int) -> int:
    """Convert chip font size into the pill height used by the renderer."""
    return max(36, int(size * 2.55))


def chip_dot_radius(size: int) -> int:
    """Return the radius of the leading color dot inside a chip."""
    return max(5, size // 2 - 1)


def chip_dot_center_x(size: int) -> int:
    """Return the horizontal center of the chip dot with balanced left padding."""
    return chip_height(size) // 2 + 4


def chip_side_padding(size: int) -> int:
    """Return the shared spacing around the chip dot and label."""
    return chip_dot_center_x(size) - chip_dot_radius(size)


def chip_text_x(size: int) -> int:
    """Return the label baseline x-position for a chip rendered at the given size."""
    return chip_dot_center_x(size) + chip_dot_radius(size) + chip_side_padding(size)


def fit_chip_font_size(value: str, desired: int, max_width: int) -> int:
    """Shrink chip text only when the edited label would overflow the pill."""
    if not value or estimated_text_width(value, desired) <= max_width:
        return desired
    scale = max_width / max(estimated_text_width(value, desired), 1)
    return max(10, math.floor(desired * scale))


def chip_width(chip: ChipConfig, size: int) -> int:
    """Compute a chip width that preserves symmetrical dot, text, and end spacing."""
    desired = chip_text_x(size) + estimated_text_width(chip.label, size) + chip_side_padding(size)
    return min(340, max(64, desired))
