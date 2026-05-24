from __future__ import annotations

from banner_studio.models import BannerConfig


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the calendar widget body as SVG fragments."""
    parts = [
        f'<rect x="{x + 32}" y="{y + 68}" width="{width - 64}" height="88" rx="12" fill="{config.theme.background_from}" stroke="{config.theme.stroke}" stroke-width="2"/>',
        f'<path d="M{x + 32} {y + 92}H{x + width - 32}" stroke="{config.theme.stroke}" stroke-width="2"/>',
    ]
    cell = (width - 92) / 5
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    for row in range(2):
        for col in range(5):
            px = x + 44 + col * cell
            py = y + 106 + row * 26
            active = (row + col) % 3 == 0 or col == 4
            fill = colors[(row + col) % 3] if active else config.theme.stroke
            opacity = "0.92" if active else "0.35"
            parts.append(
                f'<rect x="{px:.1f}" y="{py}" width="{cell - 8:.1f}" height="15" rx="4" fill="{fill}" opacity="{opacity}"/>'
            )
    return parts
