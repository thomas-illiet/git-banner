from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the incidents widget body as SVG fragments."""
    labels = (config.right_widget.lines or ["sev1", "sev2", "stable"])[:3]
    colors = [
        config.theme.accent_primary,
        config.theme.accent_secondary,
        config.theme.accent_tertiary,
    ]
    values = [0.28, 0.56, 0.84]
    parts: list[str] = []
    for index, label in enumerate(labels):
        row_y = y + 70 + index * 28
        parts.append(
            f'<rect x="{x + 30}" y="{row_y}" width="{width - 60}" height="20" rx="10" fill="{config.theme.stroke}" opacity="0.24"/>'
        )
        parts.append(f'<circle cx="{x + 43}" cy="{row_y + 10}" r="6" fill="{colors[index]}"/>')
        parts.append(
            f'<text x="{x + 58}" y="{row_y + 14}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="10" font-weight="850">{text(label[:14])}</text>'
        )
        parts.append(
            f'<path d="M{x + width - 86} {row_y + 10}H{x + width - 86 + 42 * values[index]:.1f}" stroke="{colors[index]}" stroke-width="5" stroke-linecap="round"/>'
        )
    return parts
