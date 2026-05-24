from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the checklist widget body as SVG fragments."""
    lines = config.right_widget.lines or ["lint", "test", "build"]
    parts: list[str] = []
    for index, line in enumerate(lines[:4]):
        cy = y + 72 + index * 26
        color = [
            config.theme.accent_tertiary,
            config.theme.accent_secondary,
            config.theme.accent_primary,
        ][index % 3]
        parts.append(f'<circle cx="{x + 34}" cy="{cy}" r="9" fill="{color}"/>')
        parts.append(
            f'<path d="M{x + 30} {cy}L{x + 33} {cy + 4}L{x + 40} {cy - 5}" stroke="{config.theme.panel}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
        )
        parts.append(
            f'<text x="{x + 54}" y="{cy + 5}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="13" font-weight="800">{text(line)}</text>'
        )
    return parts
