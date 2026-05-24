from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the canary widget body as SVG fragments."""
    labels = (config.right_widget.lines or ["10%", "35%", "100%"])[:3]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts: list[str] = []
    for index, label in enumerate(labels):
        px = x + 36 + index * ((width - 72) / 3)
        bar_h = 34 + index * 22
        parts.append(
            f'<rect x="{px:.1f}" y="{y + 154 - bar_h}" width="{(width - 94) / 3:.1f}" height="{bar_h}" rx="9" fill="{colors[index]}" fill-opacity="{0.24 + index * 0.18:.2f}" stroke="{colors[index]}" stroke-width="2"/>'
        )
        parts.append(
            f'<text x="{px + (width - 94) / 6:.1f}" y="{y + 174 - bar_h}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="11" font-weight="900" text-anchor="middle">{text(label[:6])}</text>'
        )
    parts.append(
        f'<path d="M{x + 32} {y + 154}H{x + width - 34}" stroke="{config.theme.stroke}" stroke-width="3" stroke-linecap="round"/>'
    )
    return parts
