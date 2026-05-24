from __future__ import annotations

from math import cos, radians, sin

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY
from banner_studio.widgets.layout import body_top


def _polar_point(cx: float, cy: float, radius: float, angle_degrees: float) -> tuple[float, float]:
    angle = radians(angle_degrees)
    return cx + cos(angle) * radius, cy + sin(angle) * radius


def _arc_path(cx: float, cy: float, radius: float, start_angle: float, end_angle: float) -> str:
    start_x, start_y = _polar_point(cx, cy, radius, start_angle)
    end_x, end_y = _polar_point(cx, cy, radius, end_angle)
    large_arc = 1 if abs(end_angle - start_angle) > 180 else 0
    return f"M{start_x:.1f} {start_y:.1f}A{radius:.1f} {radius:.1f} 0 {large_arc} 1 {end_x:.1f} {end_y:.1f}"


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the slo widget body as SVG fragments."""
    cx = x + width / 2
    cy = y + config.layout.widget_height - 46
    radius = min((width - 72) / 2, cy - body_top(y))
    track_path = _arc_path(cx, cy, radius, 180, 360)
    progress_path = _arc_path(cx, cy, radius, 180, 346)
    shine_path = _arc_path(cx, cy, radius, 286, 346)
    pill_width = min(94, width - 82)
    pill_x = cx - pill_width / 2
    pill_y = y + config.layout.widget_height - 34
    tick_paths = []
    for angle in (202, 236, 270, 304, 338):
        inner_x, inner_y = _polar_point(cx, cy, radius - 14, angle)
        outer_x, outer_y = _polar_point(cx, cy, radius - 6, angle)
        tick_paths.append(
            f'<path d="M{inner_x:.1f} {inner_y:.1f}L{outer_x:.1f} {outer_y:.1f}" stroke="{config.theme.panel_text}" stroke-width="2" opacity="0.22"/>',
        )
    return [
        '<g fill="none" stroke-linecap="round" stroke-linejoin="round">',
        f'<path d="{track_path}" stroke="{config.theme.stroke}" stroke-width="12" opacity="0.5"/>',
        f'<path d="{progress_path}" stroke="{config.theme.accent_secondary}" stroke-width="12"/>',
        f'<path d="{shine_path}" stroke="{config.theme.accent_primary}" stroke-width="4" opacity="0.65"/>',
        *tick_paths,
        "</g>",
        f'<text x="{cx - 5:.1f}" y="{y + 116}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="30" font-weight="950" text-anchor="middle">99.9</text>',
        f'<text x="{cx + 44:.1f}" y="{y + 109}" fill="{config.theme.accent_secondary}" font-family="{FONT_FAMILY}" font-size="12" font-weight="950" text-anchor="middle">%</text>',
        f'<text x="{cx:.1f}" y="{y + 133}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="10" font-weight="850" text-anchor="middle">service level</text>',
        f'<rect x="{pill_x:.1f}" y="{pill_y}" width="{pill_width:.1f}" height="18" rx="9" fill="{config.theme.accent_secondary}" fill-opacity="0.14" stroke="{config.theme.accent_secondary}" stroke-width="1.5" stroke-opacity="0.72"/>',
        f'<circle cx="{pill_x + 14:.1f}" cy="{pill_y + 9}" r="3.5" fill="{config.theme.accent_secondary}"/>',
        f'<text x="{cx + 4:.1f}" y="{pill_y + 12}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="9" font-weight="900" text-anchor="middle">healthy</text>',
    ]
