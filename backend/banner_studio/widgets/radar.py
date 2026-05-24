from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.widgets.layout import body_center_y, fitted_radius


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the radar widget body as SVG fragments."""
    cx = x + width / 2
    cy = body_center_y(config, y)
    outer_radius = fitted_radius(config, y, 50, stroke_width=2)
    parts = ['<g fill="none">']
    for radius in (outer_radius * 0.36, outer_radius * 0.66, outer_radius):
        parts.append(
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius:.1f}" stroke="{config.theme.stroke}" stroke-width="2"/>',
        )
    points = [
        (cx, cy - outer_radius * 0.9),
        (cx + outer_radius * 0.78, cy - outer_radius * 0.18),
        (cx + outer_radius * 0.38, cy + outer_radius * 0.62),
        (cx - outer_radius * 0.68, cy + outer_radius * 0.42),
        (cx - outer_radius * 0.58, cy - outer_radius * 0.34),
    ]
    point_str = " ".join(f"{px:.1f},{py:.1f}" for px, py in points)
    parts.append(
        f'<polygon points="{point_str}" fill="{config.theme.accent_tertiary}" fill-opacity="0.22" stroke="{config.theme.accent_tertiary}" stroke-width="3"/>',
    )
    parts.append("</g>")
    return parts
