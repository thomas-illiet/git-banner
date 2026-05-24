from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the dns widget body as SVG fragments."""
    cx = x + width / 2
    top = y + 74
    leaves = [x + 46, cx, x + width - 46]
    parts = [
        f'<circle cx="{cx:.1f}" cy="{top}" r="16" fill="{config.theme.accent_tertiary}"/>',
        f'<text x="{cx:.1f}" y="{top + 5}" fill="{config.theme.panel}" font-family="{FONT_FAMILY}" font-size="10" font-weight="950" text-anchor="middle">DNS</text>',
    ]
    for index, px in enumerate(leaves):
        color = [
            config.theme.accent_primary,
            config.theme.accent_secondary,
            config.theme.panel_text,
        ][index]
        parts.append(
            f'<path d="M{cx:.1f} {top + 18}L{px:.1f} {y + 132}" stroke="{config.theme.stroke}" stroke-width="3" stroke-linecap="round"/>'
        )
        parts.append(
            f'<rect x="{px - 21:.1f}" y="{y + 128}" width="42" height="26" rx="8" fill="{color}" fill-opacity="0.2" stroke="{color}" stroke-width="2"/>'
        )
    return parts
