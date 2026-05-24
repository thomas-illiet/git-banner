from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the timeline widget body as SVG fragments."""
    labels = config.right_widget.lines or ["plan", "build", "ship"]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts = [
        f'<path d="M{x + 42} {y + 70}V{y + 154}" stroke="{config.theme.stroke}" stroke-width="4" stroke-linecap="round"/>'
    ]
    for index, label in enumerate(labels[:4]):
        cy = y + 72 + index * 28
        parts.append(f'<circle cx="{x + 42}" cy="{cy}" r="10" fill="{colors[index % 3]}"/>')
        parts.append(
            f'<path d="M{x + 62} {cy}H{x + 140 + index * 12}" stroke="{config.theme.panel_text}" stroke-width="7" stroke-linecap="round" opacity="0.85"/>'
        )
        parts.append(
            f'<text x="{x + 64}" y="{cy - 10}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="10" font-weight="800">{text(label)}</text>'
        )
    return parts
