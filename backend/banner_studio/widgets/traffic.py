from __future__ import annotations

from banner_studio.models import BannerConfig


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the traffic widget body as SVG fragments."""
    cx = x + width / 2
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts: list[str] = []
    for index, color in enumerate(colors):
        offset = index * 18
        parts.append(
            f'<path d="M{x + 34} {y + 142 - offset}C{x + 80} {y + 62 + offset} {x + width - 90} {y + 62 + offset} {x + width - 34} {y + 142 - offset}" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round" opacity="0.88"/>'
        )
    for px, py, color in [
        (x + 34, y + 142, colors[0]),
        (cx, y + 82, colors[1]),
        (x + width - 34, y + 142, colors[2]),
    ]:
        parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="10" fill="{color}"/>')
    return parts
