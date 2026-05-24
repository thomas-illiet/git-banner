from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY
from banner_studio.widgets.layout import body_center_y, fitted_radius


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the coverage widget body as SVG fragments."""
    cx = x + width / 2
    cy = body_center_y(config, y)
    radius = fitted_radius(config, y, 42, stroke_width=12)
    return [
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius:.1f}" fill="none" stroke="{config.theme.stroke}" stroke-width="12" opacity="0.55"/>',
        f'<path d="M{cx - radius:.1f} {cy}A{radius} {radius} 0 1 1 {cx + radius * 0.62:.1f} {cy + radius * 0.78:.1f}" fill="none" stroke="{config.theme.accent_tertiary}" stroke-width="12" stroke-linecap="round"/>',
        f'<text x="{cx:.1f}" y="{cy + 7}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="24" font-weight="900" text-anchor="middle">92%</text>',
        f'<text x="{cx:.1f}" y="{cy + 27}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="10" font-weight="800" text-anchor="middle">coverage</text>',
    ]
