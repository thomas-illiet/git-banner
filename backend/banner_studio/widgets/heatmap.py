from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.widgets.layout import body_top


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the heatmap widget body as SVG fragments."""
    cols = 8
    rows = 5
    gap = 5
    box = min(15, (width - 70 - gap * (cols - 1)) / cols)
    start_x = x + width / 2 - (cols * box + (cols - 1) * gap) / 2
    start_y = body_top(y) + 6
    colors = [
        config.theme.stroke,
        config.theme.accent_primary,
        config.theme.accent_secondary,
        config.theme.accent_tertiary,
    ]
    parts: list[str] = []
    for row in range(rows):
        for col in range(cols):
            intensity = (row * 3 + col * 2 + col // 2) % len(colors)
            opacity = 0.28 + intensity * 0.18
            parts.append(
                f'<rect x="{start_x + col * (box + gap):.1f}" y="{start_y + row * (box + gap):.1f}" width="{box:.1f}" height="{box:.1f}" rx="4" fill="{colors[intensity]}" opacity="{opacity:.2f}"/>',
            )
    return parts
