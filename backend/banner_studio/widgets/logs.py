from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import text


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the logs widget body as SVG fragments."""
    lines = (config.right_widget.lines or ["info boot", "warn retry", "200 ok", "tail -f"])[:4]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_tertiary,
        config.theme.panel_text,
    ]
    parts: list[str] = []
    for index, line in enumerate(lines):
        row_y = y + 66 + index * 23
        parts.append(
            f'<rect x="{x + 28}" y="{row_y}" width="{width - 56}" height="17" rx="5" fill="{config.theme.background_from}" opacity="0.55"/>'
        )
        parts.append(
            f'<path d="M{x + 40} {row_y + 9}H{x + 58}" stroke="{colors[index]}" stroke-width="4" stroke-linecap="round"/>'
        )
        parts.append(
            f'<text x="{x + 70}" y="{row_y + 13}" fill="{config.theme.panel_text}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" font-weight="750">{text(line[:20])}</text>'
        )
    return parts
