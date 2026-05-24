from __future__ import annotations

from banner_studio.models import BannerConfig


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render code-like horizontal strokes for the default widget body."""
    lines = config.right_widget.lines or ["build:", "  docker", "  release"]
    colors = [config.theme.panel_text, config.theme.stroke, config.theme.accent_primary]
    return [
        f'<path d="M{x + 36} {y + 76 + index * 30}H{x + 36 + min(112, 18 + len(line) * 8)}" stroke="{colors[index % len(colors)]}" stroke-width="8" stroke-linecap="round"/>'
        for index, line in enumerate(lines[:4])
    ]
