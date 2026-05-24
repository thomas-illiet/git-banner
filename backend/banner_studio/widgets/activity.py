from __future__ import annotations

from banner_studio.models import BannerConfig


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the activity widget body as SVG fragments."""
    values = [24, 48, 32, 70, 54, 86, 62, 96]
    colors = [
        config.theme.accent_primary,
        config.theme.accent_secondary,
        config.theme.accent_tertiary,
    ]
    gap = 6
    bar_width = max(8, (width - 70 - gap * (len(values) - 1)) / len(values))
    parts: list[str] = []
    for index, value in enumerate(values):
        bx = x + 34 + index * (bar_width + gap)
        by = y + 154 - value
        parts.append(
            f'<rect x="{bx:.1f}" y="{by}" width="{bar_width:.1f}" height="{value}" rx="4" fill="{colors[index % 3]}"/>'
        )
    return parts
