from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the secrets widget body as SVG fragments."""
    cx = x + width / 2
    labels = (config.right_widget.lines or ["issue", "rotate", "expire"])[:3]
    vault_x = cx - 48
    vault_y = y + 84
    badge_y = y + config.layout.widget_height - 33
    badge_width = min(44, (width - 76) / 3)
    badge_gap = 5
    badge_start = cx - (badge_width * len(labels) + badge_gap * (len(labels) - 1)) / 2
    parts = [
        f'<rect x="{x + 34}" y="{y + 74}" width="{width - 68}" height="80" rx="20" fill="{config.theme.accent_tertiary}" fill-opacity="0.08" stroke="{config.theme.stroke}" stroke-width="2" stroke-opacity="0.7"/>',
        f'<path d="M{x + 48} {y + 118}H{x + width - 48}" stroke="{config.theme.stroke}" stroke-width="2" stroke-dasharray="4 7" opacity="0.35"/>',
        f'<path d="M{cx - 30:.1f} {vault_y + 10}V{vault_y - 8}C{cx - 30:.1f} {vault_y - 32} {cx + 30:.1f} {vault_y - 32} {cx + 30:.1f} {vault_y - 8}V{vault_y + 10}" stroke="{config.theme.stroke}" stroke-width="13" stroke-linecap="round" opacity="0.42"/>',
        f'<path d="M{cx - 30:.1f} {vault_y + 10}V{vault_y - 8}C{cx - 30:.1f} {vault_y - 32} {cx + 30:.1f} {vault_y - 32} {cx + 30:.1f} {vault_y - 8}V{vault_y + 10}" stroke="{config.theme.accent_tertiary}" stroke-width="7" stroke-linecap="round"/>',
        f'<rect x="{vault_x:.1f}" y="{vault_y}" width="96" height="60" rx="16" fill="{config.theme.background_from}" stroke="{config.theme.accent_secondary}" stroke-width="2.5" stroke-opacity="0.8"/>',
        f'<rect x="{vault_x + 10:.1f}" y="{vault_y + 10}" width="76" height="40" rx="11" fill="{config.theme.panel}" fill-opacity="0.36" stroke="{config.theme.stroke}" stroke-width="1.5" stroke-opacity="0.6"/>',
        f'<circle cx="{vault_x + 18:.1f}" cy="{vault_y + 20}" r="4" fill="{config.theme.accent_primary}"/>',
        f'<circle cx="{vault_x + 78:.1f}" cy="{vault_y + 20}" r="4" fill="{config.theme.accent_tertiary}"/>',
        f'<circle cx="{cx:.1f}" cy="{vault_y + 29}" r="10" fill="{config.theme.accent_secondary}"/>',
        f'<path d="M{cx:.1f} {vault_y + 39}V{vault_y + 51}" stroke="{config.theme.accent_secondary}" stroke-width="7" stroke-linecap="round"/>',
        f'<path d="M{vault_x + 16:.1f} {vault_y + 70}H{vault_x + 80:.1f}" stroke="{config.theme.accent_tertiary}" stroke-width="4" stroke-linecap="round" opacity="0.9"/>',
    ]
    for index, label in enumerate(labels):
        bx = badge_start + index * (badge_width + badge_gap)
        color = [
            config.theme.accent_primary,
            config.theme.accent_secondary,
            config.theme.accent_tertiary,
        ][index % 3]
        parts.append(
            f'<rect x="{bx:.1f}" y="{badge_y}" width="{badge_width:.1f}" height="15" rx="7.5" fill="{color}" fill-opacity="0.14" stroke="{color}" stroke-width="1.2" stroke-opacity="0.62"/>'
        )
        parts.append(
            f'<text x="{bx + badge_width / 2:.1f}" y="{badge_y + 10.5}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="7" font-weight="900" text-anchor="middle">{text(label[:6])}</text>'
        )
    return parts
