from __future__ import annotations

from banner_studio.models import BannerConfig


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the stats widget body as SVG fragments."""
    values = [0.42, 0.72, 0.58, 0.88]
    colors = [
        config.theme.accent_primary,
        config.theme.accent_secondary,
        config.theme.accent_tertiary,
        config.theme.panel_text,
    ]
    parts: list[str] = []
    for index, value in enumerate(values):
        line_y = y + 74 + index * 24
        parts.append(
            f'<path d="M{x + 32} {line_y}H{x + width - 34}" stroke="{config.theme.stroke}" stroke-width="8" stroke-linecap="round" opacity="0.5"/>',
        )
        parts.append(
            f'<path d="M{x + 32} {line_y}H{x + 32 + (width - 66) * value:.1f}" stroke="{colors[index]}" stroke-width="8" stroke-linecap="round"/>',
        )
    return parts
