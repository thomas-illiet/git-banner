from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.widgets.layout import body_top


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the replicas widget body as SVG fragments."""
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    box = min(32, (width - 86) / 3)
    start_x = x + width / 2 - (box * 3 + 18 * 2) / 2
    start_y = body_top(y) + 14
    parts: list[str] = []
    for row in range(2):
        for col in range(3):
            index = row * 3 + col
            px = start_x + col * (box + 18)
            py = start_y + row * (box + 14)
            color = colors[index % 3]
            parts.append(
                f'<rect x="{px:.1f}" y="{py:.1f}" width="{box:.1f}" height="{box:.1f}" rx="9" fill="{color}" fill-opacity="0.18" stroke="{color}" stroke-width="2"/>'
            )
            parts.append(
                f'<circle cx="{px + box - 8:.1f}" cy="{py + 8:.1f}" r="4" fill="{config.theme.accent_tertiary if index != 4 else config.theme.accent_primary}"/>'
            )
    return parts
