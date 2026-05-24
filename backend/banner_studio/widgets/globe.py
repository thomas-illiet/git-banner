from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.widgets.layout import body_center_y, fitted_radius


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the globe widget body as SVG fragments."""
    cx = x + width / 2
    cy = body_center_y(config, y)
    radius = fitted_radius(config, y, 46, stroke_width=2)
    parts = [
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius:.1f}" fill="{config.theme.accent_tertiary}" fill-opacity="0.08" stroke="{config.theme.stroke}" stroke-width="2"/>',
        f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{radius:.1f}" ry="{radius * 0.42:.1f}" fill="none" stroke="{config.theme.stroke}" stroke-width="2"/>',
        f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{radius * 0.46:.1f}" ry="{radius:.1f}" fill="none" stroke="{config.theme.stroke}" stroke-width="2"/>',
        f'<path d="M{cx - radius:.1f} {cy:.1f}H{cx + radius:.1f}" stroke="{config.theme.stroke}" stroke-width="2"/>',
    ]
    points = [
        (cx - radius * 0.62, cy - radius * 0.34),
        (cx + radius * 0.76, cy - radius * 0.18),
        (cx + radius * 0.26, cy + radius * 0.58),
        (cx - radius * 0.82, cy + radius * 0.3),
    ]
    for index, (px, py) in enumerate(points):
        color = [
            config.theme.accent_tertiary,
            config.theme.accent_secondary,
            config.theme.accent_primary,
        ][index % 3]
        parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="{color}"/>')
    return parts
