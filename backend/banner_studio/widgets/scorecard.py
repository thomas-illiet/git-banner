from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the scorecard widget body as SVG fragments."""
    labels = (config.right_widget.lines or ["quality", "speed", "risk"])[:3]
    values = [0.88, 0.72, 0.54]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts: list[str] = []
    card_width = (width - 78) / 3
    for index, label in enumerate(labels):
        px = x + 30 + index * (card_width + 9)
        parts.append(
            f'<rect x="{px:.1f}" y="{y + 74}" width="{card_width:.1f}" height="76" rx="12" fill="{colors[index]}" fill-opacity="0.16" stroke="{colors[index]}" stroke-width="2"/>',
        )
        parts.append(
            f'<text x="{px + card_width / 2:.1f}" y="{y + 108}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="20" font-weight="950" text-anchor="middle">{int(values[index] * 100)}</text>',
        )
        parts.append(
            f'<text x="{px + card_width / 2:.1f}" y="{y + 132}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="9" font-weight="800" text-anchor="middle">{text(label[:9])}</text>',
        )
    return parts
