from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.widgets.layout import body_center_y, fitted_radius


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the dependencies widget body as SVG fragments."""
    cx = x + width / 2
    cy = body_center_y(config, y)
    radius = fitted_radius(config, y, 48, stroke_width=3)
    nodes = [
        (cx, cy - radius * 0.82, config.theme.accent_tertiary),
        (cx + radius * 0.9, cy - radius * 0.04, config.theme.accent_secondary),
        (cx + radius * 0.48, cy + radius * 0.68, config.theme.panel_text),
        (cx - radius * 0.86, cy + radius * 0.5, config.theme.accent_primary),
        (cx - radius * 0.94, cy - radius * 0.32, config.theme.muted),
    ]
    parts = ['<g stroke-width="3" stroke-linecap="round">']
    for px, py, _color in nodes[1:]:
        parts.append(
            f'<path d="M{cx:.1f} {cy - radius * 0.82:.1f}L{px:.1f} {py:.1f}" stroke="{config.theme.stroke}"/>'
        )
    for px, py, color in nodes:
        parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="12" fill="{color}"/>')
    parts.append("</g>")
    return parts
