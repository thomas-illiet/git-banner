from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the latency widget body as SVG fragments."""
    values = [0.32, 0.54, 0.42, 0.74, 0.58, 0.88, 0.48]
    chart_top = y + 100
    chart_bottom = y + config.layout.widget_height - 34
    chart_height = chart_bottom - chart_top
    bar_gap = 7
    bar_width = max(7, (width - 74 - bar_gap * (len(values) - 1)) / len(values))
    target_y = chart_top + chart_height * 0.36
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_tertiary,
        config.theme.panel_text,
        config.theme.accent_primary,
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts = [
        f'<text x="{x + 32}" y="{y + 73}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="9" font-weight="900">p95 latency</text>',
        f'<text x="{x + 32}" y="{y + 96}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="24" font-weight="950">184</text>',
        f'<text x="{x + 82}" y="{y + 96}" fill="{config.theme.accent_secondary}" font-family="{FONT_FAMILY}" font-size="13" font-weight="950">ms</text>',
        f'<rect x="{x + width - 92}" y="{y + 74}" width="58" height="18" rx="9" fill="{config.theme.accent_secondary}" fill-opacity="0.14" stroke="{config.theme.accent_secondary}" stroke-width="1.5" stroke-opacity="0.72"/>',
        f'<text x="{x + width - 63}" y="{y + 87}" fill="{config.theme.accent_secondary}" font-family="{FONT_FAMILY}" font-size="8.5" font-weight="950" text-anchor="middle">under</text>',
        f'<path d="M{x + 34} {target_y:.1f}H{x + width - 34}" stroke="{config.theme.accent_secondary}" stroke-width="2" stroke-dasharray="4 5" stroke-linecap="round" opacity="0.72"/>',
        f'<path d="M{x + 34} {chart_bottom:.1f}H{x + width - 34}" stroke="{config.theme.stroke}" stroke-width="3" stroke-linecap="round"/>',
    ]
    for index, value in enumerate(values):
        bx = x + 36 + index * (bar_width + bar_gap)
        bar_height = chart_height * value
        bar_top = chart_bottom - bar_height
        opacity = 0.58 + index * 0.045
        parts.append(
            f'<rect x="{bx:.1f}" y="{chart_top:.1f}" width="{bar_width:.1f}" height="{chart_height:.1f}" rx="5" fill="{config.theme.stroke}" opacity="0.2"/>'
        )
        parts.append(
            f'<rect x="{bx:.1f}" y="{bar_top:.1f}" width="{bar_width:.1f}" height="{bar_height:.1f}" rx="5" fill="{colors[index]}" opacity="{opacity:.2f}"/>'
        )
    marker_x = x + 36 + 5 * (bar_width + bar_gap) + bar_width / 2
    marker_y = chart_bottom - chart_height * values[5]
    parts.extend(
        [
            f'<circle cx="{marker_x:.1f}" cy="{marker_y:.1f}" r="5" fill="{config.theme.panel}" stroke="{config.theme.accent_secondary}" stroke-width="2.5"/>',
            f'<text x="{x + width - 34}" y="{chart_top + 5:.1f}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="8" font-weight="900" text-anchor="end">200ms budget</text>',
        ]
    )
    return parts
