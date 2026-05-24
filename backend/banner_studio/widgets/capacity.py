from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the capacity widget body as SVG fragments."""
    cols = 6
    gap = 6
    slot_width = max(12, (width - 70 - gap * (cols - 1)) / cols)
    active = [True, True, True, True, False, False]
    parts: list[str] = []
    for index in range(cols):
        px = x + 34 + index * (slot_width + gap)
        fill = config.theme.accent_tertiary if active[index] else config.theme.stroke
        opacity = "0.84" if active[index] else "0.28"
        parts.append(
            f'<rect x="{px:.1f}" y="{y + 86}" width="{slot_width:.1f}" height="68" rx="8" fill="{fill}" opacity="{opacity}"/>'
        )
    parts.append(
        f'<path d="M{x + 34} {y + 72}H{x + width - 34}" stroke="{config.theme.stroke}" stroke-width="5" stroke-linecap="round"/>'
    )
    parts.append(
        f'<text x="{x + width - 34}" y="{y + 74}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="12" font-weight="900" text-anchor="end">67%</text>'
    )
    return parts
