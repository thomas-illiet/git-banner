from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the cost widget body as SVG fragments."""
    values = [0.48, 0.72, 0.61, 0.86]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
        config.theme.panel_text,
    ]
    chart_top = y + 104
    chart_bottom = y + config.layout.widget_height - 36
    chart_height = chart_bottom - chart_top
    gap = 9
    bar_width = max(12, (width - 76 - gap * (len(values) - 1)) / len(values))
    trend_points = []
    parts = [
        f'<text x="{x + 32}" y="{y + 82}" fill="{config.theme.accent_secondary}" font-family="{FONT_FAMILY}" font-size="24" font-weight="950">$42k</text>',
        f'<text x="{x + width - 34}" y="{y + 74}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="10" font-weight="850" text-anchor="end">monthly</text>',
        f'<rect x="{x + width - 76}" y="{y + 82}" width="42" height="18" rx="9" fill="{config.theme.accent_tertiary}" fill-opacity="0.16" stroke="{config.theme.accent_tertiary}" stroke-width="1.5" stroke-opacity="0.72"/>',
        f'<text x="{x + width - 55}" y="{y + 95}" fill="{config.theme.accent_tertiary}" font-family="{FONT_FAMILY}" font-size="9" font-weight="950" text-anchor="middle">-8%</text>',
        f'<path d="M{x + 32} {chart_top + chart_height * 0.34:.1f}H{x + width - 34}" stroke="{config.theme.stroke}" stroke-width="1.5" opacity="0.32"/>',
        f'<path d="M{x + 32} {chart_top + chart_height * 0.68:.1f}H{x + width - 34}" stroke="{config.theme.stroke}" stroke-width="1.5" opacity="0.22"/>',
    ]
    for index, value in enumerate(values):
        bx = x + 34 + index * (bar_width + gap)
        bar_height = chart_height * value
        bar_top = chart_bottom - bar_height
        trend_points.append((bx + bar_width / 2, bar_top + 4))
        parts.append(
            f'<rect x="{bx:.1f}" y="{chart_top}" width="{bar_width:.1f}" height="{chart_height}" rx="7" fill="{config.theme.stroke}" opacity="0.22"/>'
        )
        parts.append(
            f'<rect x="{bx:.1f}" y="{bar_top:.1f}" width="{bar_width:.1f}" height="{bar_height:.1f}" rx="7" fill="{colors[index]}" opacity="0.9"/>'
        )
    point_str = " ".join(f"{px:.1f},{py:.1f}" for px, py in trend_points)
    parts.extend(
        [
            f'<polyline points="{point_str}" fill="none" stroke="{config.theme.accent_secondary}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity="0.9"/>',
            *[
                f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3" fill="{config.theme.panel}" stroke="{config.theme.accent_secondary}" stroke-width="2"/>'
                for px, py in trend_points
            ],
            f'<rect x="{x + 34}" y="{y + config.layout.widget_height - 32}" width="{min(98, width - 68):.1f}" height="14" rx="7" fill="{config.theme.accent_tertiary}" fill-opacity="0.13" stroke="{config.theme.accent_tertiary}" stroke-width="1.4" stroke-opacity="0.65"/>',
            f'<circle cx="{x + 47}" cy="{y + config.layout.widget_height - 25}" r="3" fill="{config.theme.accent_tertiary}"/>',
            f'<text x="{x + 58}" y="{y + config.layout.widget_height - 22}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="8.5" font-weight="900">on track</text>',
        ]
    )
    return parts
