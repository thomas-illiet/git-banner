from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the rollback widget body as SVG fragments."""
    left_x = x + 60
    right_x = x + width - 58
    mid_x = x + width / 2
    top_y = y + 76
    node_y = y + 116
    badge_width = min(132, width - 68)
    badge_x = x + width / 2 - badge_width / 2
    badge_y = y + config.layout.widget_height - 34
    track_path = (
        f"M{right_x:.1f} {node_y:.1f}"
        f"C{right_x - 34:.1f} {node_y:.1f} {mid_x + 28:.1f} {top_y:.1f} {mid_x - 8:.1f} {top_y:.1f}"
        f"H{left_x + 2:.1f}"
        f"C{left_x - 18:.1f} {top_y:.1f} {left_x - 18:.1f} {node_y:.1f} {left_x:.1f} {node_y:.1f}"
    )
    return [
        f'<path d="{track_path}" fill="none" stroke="{config.theme.stroke}" stroke-width="13" stroke-linecap="round" opacity="0.45"/>',
        f'<path d="{track_path}" fill="none" stroke="{config.theme.accent_tertiary}" stroke-width="5" stroke-linecap="round" opacity="0.92"/>',
        f'<path d="M{left_x + 18:.1f} {top_y - 13:.1f}L{left_x - 4:.1f} {top_y:.1f}L{left_x + 18:.1f} {top_y + 13:.1f}" fill="none" stroke="{config.theme.accent_primary}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<circle cx="{right_x:.1f}" cy="{node_y:.1f}" r="18" fill="{config.theme.accent_secondary}" fill-opacity="0.14" stroke="{config.theme.accent_secondary}" stroke-width="2"/>',
        f'<circle cx="{right_x:.1f}" cy="{node_y:.1f}" r="8" fill="{config.theme.accent_secondary}"/>',
        f'<text x="{right_x:.1f}" y="{node_y + 3:.1f}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="7" font-weight="950" text-anchor="middle">v2</text>',
        f'<circle cx="{left_x:.1f}" cy="{node_y:.1f}" r="18" fill="{config.theme.accent_primary}" fill-opacity="0.14" stroke="{config.theme.accent_primary}" stroke-width="2"/>',
        f'<circle cx="{left_x:.1f}" cy="{node_y:.1f}" r="8" fill="{config.theme.accent_primary}"/>',
        f'<text x="{left_x:.1f}" y="{node_y + 3:.1f}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="7" font-weight="950" text-anchor="middle">v1</text>',
        f'<rect x="{badge_x:.1f}" y="{badge_y}" width="{badge_width:.1f}" height="18" rx="9" fill="{config.theme.accent_primary}" fill-opacity="0.14" stroke="{config.theme.accent_primary}" stroke-width="1.5" stroke-opacity="0.72"/>',
        f'<circle cx="{badge_x + 14:.1f}" cy="{badge_y + 9}" r="3.5" fill="{config.theme.accent_primary}"/>',
        f'<text x="{badge_x + badge_width / 2 + 8:.1f}" y="{badge_y + 12}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="9" font-weight="900" text-anchor="middle">rollback ready</text>',
    ]
