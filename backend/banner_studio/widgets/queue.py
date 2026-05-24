from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the queue widget body as SVG fragments."""
    lines = (config.right_widget.lines or ["queued", "running", "done"])[:4]
    colors = [
        config.theme.accent_primary,
        config.theme.accent_secondary,
        config.theme.accent_tertiary,
        config.theme.panel_text,
    ]
    parts: list[str] = []
    for index, line in enumerate(lines):
        row_y = y + 70 + index * 24
        parts.append(
            f'<rect x="{x + 30}" y="{row_y}" width="{width - 60}" height="18" rx="9" fill="{config.theme.stroke}" opacity="0.28"/>',
        )
        parts.append(
            f'<circle cx="{x + 42}" cy="{row_y + 9}" r="5" fill="{colors[index % len(colors)]}"/>'
        )
        parts.append(
            f'<text x="{x + 56}" y="{row_y + 13}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="10" font-weight="800">{text(line[:18])}</text>',
        )
        parts.append(
            f'<path d="M{x + width - 78} {row_y + 9}H{x + width - 38}" stroke="{colors[index % len(colors)]}" stroke-width="5" stroke-linecap="round"/>',
        )
    return parts
