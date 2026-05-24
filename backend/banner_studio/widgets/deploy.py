from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the deploy widget body as SVG fragments."""
    stages = [
        ("dev", config.theme.accent_tertiary),
        ("stg", config.theme.accent_secondary),
        ("prod", config.theme.accent_primary),
    ]
    step = (width - 68) / 2
    parts: list[str] = []
    for index, (label, color) in enumerate(stages):
        px = x + 34 + index * step
        parts.append(
            f'<rect x="{px - 16:.1f}" y="{y + 92}" width="32" height="32" rx="8" fill="{color}"/>'
        )
        parts.append(
            f'<text x="{px:.1f}" y="{y + 142}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="11" font-weight="800" text-anchor="middle">{label}</text>'
        )
        if index < 2:
            parts.append(
                f'<path d="M{px + 22:.1f} {y + 108}H{px + step - 22:.1f}" stroke="{config.theme.stroke}" stroke-width="4" stroke-linecap="round"/>'
            )
            parts.append(
                f'<path d="M{px + step - 32:.1f} {y + 100}L{px + step - 22:.1f} {y + 108}L{px + step - 32:.1f} {y + 116}" stroke="{config.theme.stroke}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
            )
    return parts
