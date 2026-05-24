from __future__ import annotations

from banner_studio.models import BannerConfig


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the pipeline widget body as SVG fragments."""
    cy = y + 112
    xs = [x + 38, x + width / 2, x + width - 38]
    parts = [f'<path d="M{xs[0]} {cy}H{xs[2]}" stroke="{config.theme.stroke}" stroke-width="4"/>']
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    for index, value in enumerate(xs):
        parts.append(f'<circle cx="{value:.1f}" cy="{cy}" r="17" fill="{colors[index]}"/>')
        parts.append(
            f'<circle cx="{value:.1f}" cy="{cy}" r="7" fill="{config.theme.panel_text}" opacity="0.9"/>',
        )
    return parts
