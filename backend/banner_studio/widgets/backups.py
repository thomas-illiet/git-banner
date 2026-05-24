from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the backups widget body as SVG fragments."""
    parts: list[str] = []
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    for index in range(3):
        px = x + 42 + index * 28
        py = y + 88 - index * 12
        parts.append(
            f'<rect x="{px}" y="{py}" width="{width - 112}" height="58" rx="13" fill="{colors[index]}" fill-opacity="0.14" stroke="{colors[index]}" stroke-width="2"/>'
        )
    parts.append(
        f'<path d="M{x + width - 70} {y + 130}L{x + width - 56} {y + 144}L{x + width - 30} {y + 104}" stroke="{config.theme.accent_tertiary}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    parts.append(
        f'<text x="{x + 40}" y="{y + 158}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="10" font-weight="850">snapshots</text>'
    )
    return parts
