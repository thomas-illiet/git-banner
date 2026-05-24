from __future__ import annotations

import math

from banner_studio.models import BannerConfig
from banner_studio.widgets.layout import body_center_y, fitted_radius


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the cron widget body as SVG fragments."""
    cx = x + width / 2
    cy = body_center_y(config, y)
    radius = fitted_radius(config, y, 44, stroke_width=3)
    parts = [
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius:.1f}" fill="{config.theme.background_from}" stroke="{config.theme.stroke}" stroke-width="3"/>',
        f'<path d="M{cx:.1f} {cy:.1f}V{cy - radius * 0.62:.1f}M{cx:.1f} {cy:.1f}L{cx + radius * 0.52:.1f} {cy + radius * 0.34:.1f}" stroke="{config.theme.accent_tertiary}" stroke-width="6" stroke-linecap="round"/>',
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6" fill="{config.theme.accent_secondary}"/>',
    ]
    for angle in range(0, 360, 45):
        rad = math.radians(angle)
        x1 = cx + math.cos(rad) * (radius - 10)
        y1 = cy + math.sin(rad) * (radius - 10)
        x2 = cx + math.cos(rad) * (radius - 4)
        y2 = cy + math.sin(rad) * (radius - 4)
        parts.append(
            f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{config.theme.muted}" stroke-width="2" stroke-linecap="round"/>'
        )
    return parts
