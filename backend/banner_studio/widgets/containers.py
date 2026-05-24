from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the containers widget body as SVG fragments."""
    labels = (config.right_widget.lines or ["api", "worker", "nginx"])[:3]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts: list[str] = []
    for index, label in enumerate(labels):
        box_y = y + 72 + index * 28
        parts.append(
            f'<rect x="{x + 34 + index * 12}" y="{box_y}" width="{width - 86}" height="21" rx="6" fill="{colors[index]}" fill-opacity="0.18" stroke="{colors[index]}" stroke-width="2"/>'
        )
        parts.append(
            f'<rect x="{x + 46 + index * 12}" y="{box_y + 6}" width="16" height="9" rx="3" fill="{colors[index]}"/>'
        )
        parts.append(
            f'<text x="{x + 72 + index * 12}" y="{box_y + 15}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="10" font-weight="850">{text(label[:12])}</text>'
        )
    return parts
