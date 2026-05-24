from __future__ import annotations

from banner_studio.models import BannerConfig


def render(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the migrations widget body as SVG fragments."""
    left = x + 48
    right = x + width - 74
    parts = [
        f'<ellipse cx="{left}" cy="{y + 82}" rx="28" ry="11" fill="{config.theme.accent_tertiary}" opacity="0.82"/>',
        f'<rect x="{left - 28}" y="{y + 82}" width="56" height="54" fill="{config.theme.accent_tertiary}" fill-opacity="0.16" stroke="{config.theme.accent_tertiary}" stroke-width="2"/>',
        f'<ellipse cx="{left}" cy="{y + 136}" rx="28" ry="11" fill="{config.theme.accent_tertiary}" fill-opacity="0.2" stroke="{config.theme.accent_tertiary}" stroke-width="2"/>',
        f'<ellipse cx="{right}" cy="{y + 82}" rx="28" ry="11" fill="{config.theme.accent_secondary}" opacity="0.82"/>',
        f'<rect x="{right - 28}" y="{y + 82}" width="56" height="54" fill="{config.theme.accent_secondary}" fill-opacity="0.16" stroke="{config.theme.accent_secondary}" stroke-width="2"/>',
        f'<ellipse cx="{right}" cy="{y + 136}" rx="28" ry="11" fill="{config.theme.accent_secondary}" fill-opacity="0.2" stroke="{config.theme.accent_secondary}" stroke-width="2"/>',
        f'<path d="M{left + 42} {y + 109}H{right - 42}" stroke="{config.theme.stroke}" stroke-width="5" stroke-linecap="round"/>',
        f'<path d="M{right - 52} {y + 99}L{right - 42} {y + 109}L{right - 52} {y + 119}" stroke="{config.theme.stroke}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
    ]
    return parts
