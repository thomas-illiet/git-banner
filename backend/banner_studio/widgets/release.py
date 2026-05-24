from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the release widget body as SVG fragments."""
    return [
        f'<path d="M{x + 32} {y + 78}H{x + width - 40}L{x + width - 22} {y + 102}L{x + width - 40} {y + 126}H{x + 32}Z" fill="{config.theme.accent_secondary}" opacity="0.2" stroke="{config.theme.accent_secondary}" stroke-width="2"/>',
        f'<circle cx="{x + 52}" cy="{y + 102}" r="7" fill="{config.theme.accent_secondary}"/>',
        f'<text x="{x + 72}" y="{y + 108}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="22" font-weight="900">v1.0.0</text>',
        f'<path d="M{x + 40} {y + 148}H{x + width - 34}" stroke="{config.theme.stroke}" stroke-width="8" stroke-linecap="round"/>',
        f'<path d="M{x + 40} {y + 148}H{x + width - 82}" stroke="{config.theme.accent_tertiary}" stroke-width="8" stroke-linecap="round"/>',
    ]
