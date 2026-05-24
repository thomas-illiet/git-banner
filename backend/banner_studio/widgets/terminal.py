from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import text


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the terminal widget body as SVG fragments."""
    lines = config.right_widget.lines or ["> npm test", "all presets ok", "svg ready"]
    parts: list[str] = []
    for index, line in enumerate(lines[:4]):
        color = config.theme.accent_tertiary if index == 0 else config.theme.panel_text
        parts.append(
            f'<text x="{x + 30}" y="{y + 76 + index * 25}" fill="{color}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="14" font-weight="700">{text(line)}</text>',
        )
    return parts
