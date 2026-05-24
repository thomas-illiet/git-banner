from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the flow widget body as SVG fragments."""
    labels = (config.right_widget.lines or ["input", "work", "ship"])[:3]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    cy = y + 112
    step = (width - 80) / 2
    parts: list[str] = []
    for index, label in enumerate(labels):
        px = x + 40 + index * step
        parts.append(
            f'<circle cx="{px:.1f}" cy="{cy}" r="20" fill="{colors[index]}" fill-opacity="0.2" stroke="{colors[index]}" stroke-width="3"/>'
        )
        parts.append(f'<circle cx="{px:.1f}" cy="{cy}" r="7" fill="{colors[index]}"/>')
        parts.append(
            f'<text x="{px:.1f}" y="{cy + 42}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="10" font-weight="800" text-anchor="middle">{text(label[:9])}</text>',
        )
        if index < len(labels) - 1:
            next_x = x + 40 + (index + 1) * step
            parts.append(
                f'<path d="M{px + 24:.1f} {cy}H{next_x - 24:.1f}" stroke="{config.theme.stroke}" stroke-width="4" stroke-linecap="round"/>'
            )
            parts.append(
                f'<path d="M{next_x - 34:.1f} {cy - 8}L{next_x - 24:.1f} {cy}L{next_x - 34:.1f} {cy + 8}" stroke="{config.theme.stroke}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
            )
    return parts
