from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.widgets.layout import body_top


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the packages widget body as SVG fragments."""
    box_size = min(38, (config.layout.widget_height - 92) / 2)
    start_x = x + width / 2 - box_size * 1.55
    start_y = body_top(y) + 8
    parts: list[str] = []
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    for row in range(2):
        for col in range(3):
            px = start_x + col * (box_size + 8)
            py = start_y + row * (box_size + 10)
            color = colors[(row + col) % 3]
            parts.append(
                f'<rect x="{px:.1f}" y="{py}" width="{box_size}" height="{box_size}" rx="9" fill="{color}" opacity="0.22" stroke="{color}" stroke-width="2"/>'
            )
            parts.append(
                f'<path d="M{px + 10:.1f} {py + 15}H{px + box_size - 10:.1f}M{px + 10:.1f} {py + 27}H{px + box_size - 14:.1f}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>'
            )
    return parts
