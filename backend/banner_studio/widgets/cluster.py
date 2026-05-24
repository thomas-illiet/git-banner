from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.widgets.layout import body_center_y


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the cluster widget body as SVG fragments."""
    cx = x + width / 2
    cy = body_center_y(config, y)
    positions = [
        (cx - 54, cy - 32),
        (cx, cy - 46),
        (cx + 54, cy - 32),
        (cx - 42, cy + 32),
        (cx + 42, cy + 32),
        (cx, cy + 6),
    ]
    parts = [
        f'<path d="M{cx - 54:.1f} {cy - 32}L{cx:.1f} {cy + 6}L{cx + 54:.1f} {cy - 32}M{cx - 42:.1f} {cy + 32}L{cx:.1f} {cy + 6}L{cx + 42:.1f} {cy + 32}M{cx:.1f} {cy - 46}L{cx:.1f} {cy + 6}" stroke="{config.theme.stroke}" stroke-width="3" stroke-linecap="round"/>'
    ]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    for index, (px, py) in enumerate(positions):
        parts.append(
            f'<rect x="{px - 13:.1f}" y="{py - 13:.1f}" width="26" height="26" rx="8" fill="{colors[index % 3]}" fill-opacity="0.2" stroke="{colors[index % 3]}" stroke-width="3"/>'
        )
    return parts
