from __future__ import annotations

from banner_studio.models import BannerConfig


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the gateway widget body as SVG fragments."""
    gate_x = x + 42
    gate_y = y + 88
    routes = [y + 78, y + 112, y + 146]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts = [
        f'<rect x="{gate_x}" y="{gate_y}" width="52" height="52" rx="14" fill="{config.theme.accent_tertiary}" fill-opacity="0.16" stroke="{config.theme.accent_tertiary}" stroke-width="3"/>',
        f'<path d="M{x + 28} {y + 114}H{gate_x}" stroke="{config.theme.stroke}" stroke-width="5" stroke-linecap="round"/>',
    ]
    for index, route_y in enumerate(routes):
        parts.append(
            f'<path d="M{gate_x + 58} {y + 114}C{x + width - 112} {y + 114} {x + width - 112} {route_y} {x + width - 42} {route_y}" fill="none" stroke="{colors[index]}" stroke-width="4" stroke-linecap="round"/>'
        )
        parts.append(f'<circle cx="{x + width - 38}" cy="{route_y}" r="7" fill="{colors[index]}"/>')
    return parts
