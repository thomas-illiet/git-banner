from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the cache widget body as SVG fragments."""
    labels = (config.right_widget.lines or ["hit", "warm", "miss"])[:3]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts: list[str] = []
    for index, label in enumerate(labels):
        row_y = y + 72 + index * 28
        parts.append(
            f'<rect x="{x + 32}" y="{row_y}" width="{width - 64}" height="20" rx="10" fill="{colors[index]}" fill-opacity="0.16" stroke="{colors[index]}" stroke-width="2"/>'
        )
        parts.append(
            f'<path d="M{x + 48} {row_y + 10}H{x + 48 + (width - 108) * (0.88 - index * 0.22):.1f}" stroke="{colors[index]}" stroke-width="5" stroke-linecap="round"/>'
        )
        parts.append(
            f'<text x="{x + width - 62}" y="{row_y + 14}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="10" font-weight="850">{text(label[:6])}</text>'
        )
    return parts
