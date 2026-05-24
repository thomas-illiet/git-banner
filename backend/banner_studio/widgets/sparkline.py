from __future__ import annotations

from banner_studio.models import BannerConfig


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the sparkline widget body as SVG fragments."""
    points = [
        (x + 30, y + 138),
        (x + 58, y + 112),
        (x + 86, y + 122),
        (x + 114, y + 84),
        (x + 142, y + 96),
        (x + width - 32, y + 70),
    ]
    point_str = " ".join(f"{px:.1f},{py:.1f}" for px, py in points)
    return [
        f'<polyline points="{point_str}" fill="none" stroke="{config.theme.accent_tertiary}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<polyline points="{point_str} {x + width - 32},{y + 154} {x + 30},{y + 154}" fill="{config.theme.accent_tertiary}" opacity="0.12"/>',
        *[
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4" fill="{config.theme.accent_secondary}"/>'
            for px, py in points[1::2]
        ],
    ]
