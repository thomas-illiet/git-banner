from __future__ import annotations

from banner_studio.models import BannerConfig


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the firewall widget body as SVG fragments."""
    colors = [
        config.theme.accent_primary,
        config.theme.accent_secondary,
        config.theme.accent_tertiary,
    ]
    parts: list[str] = []
    for row in range(4):
        for col in range(3):
            brick_w = (width - 86) / 3
            bx = x + 34 + col * (brick_w + 4) + (row % 2) * 8
            by = y + 74 + row * 20
            parts.append(
                f'<rect x="{bx:.1f}" y="{by}" width="{brick_w:.1f}" height="14" rx="4" fill="{config.theme.stroke}" opacity="0.44"/>'
            )
    for index, color in enumerate(colors):
        py = y + 78 + index * 34
        parts.append(
            f'<path d="M{x + width - 36} {py}H{x + width - 86}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>'
        )
        parts.append(
            f'<path d="M{x + width - 76} {py - 7}L{x + width - 86} {py}L{x + width - 76} {py + 7}" stroke="{color}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    return parts
