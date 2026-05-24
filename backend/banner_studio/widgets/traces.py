from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the traces widget body as SVG fragments."""
    labels = (config.right_widget.lines or ["api", "db", "cache", "queue"])[:4]
    spans = [0.92, 0.58, 0.38, 0.7]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
        config.theme.panel_text,
    ]
    parts: list[str] = []
    for index, label in enumerate(labels):
        row_y = y + 70 + index * 24
        offset = index * 14
        parts.append(
            f'<text x="{x + 30}" y="{row_y + 12}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="9" font-weight="850">{text(label[:7])}</text>'
        )
        parts.append(
            f'<rect x="{x + 78 + offset}" y="{row_y}" width="{max(24, (width - 120 - offset) * spans[index]):.1f}" height="14" rx="7" fill="{colors[index]}" opacity="0.84"/>'
        )
    return parts
