from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text
from banner_studio.widgets.registry import WIDGET_RENDERERS


def render_widget(config: BannerConfig, x: int) -> str:
    """Render the right-side widget shell and dispatch its visual body."""
    widget = config.right_widget
    if widget.kind == "none":
        return ""
    theme = config.theme
    layout = config.layout
    height = layout.widget_height
    y = max(54, min(config.canvas.height - height - 48, 96))
    width = min(layout.widget_width, config.canvas.width - x - config.canvas.safe_margin)
    panel_opacity = "0.78" if config.effects.glass else "0.92"
    parts = [
        '<g opacity="0.94">',
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="20" fill="{theme.panel}" fill-opacity="{panel_opacity}" stroke="{theme.stroke}" stroke-width="2"/>',
        f'<path d="M{x + 28} {y + 44}H{x + width - 28}" stroke="{theme.stroke}" stroke-width="2"/>',
        f'<path d="M{x + 30} {y + 28}H{x + 48}" stroke="{theme.accent_tertiary}" stroke-width="6" stroke-linecap="round"/>',
        f'<path d="M{x + 60} {y + 28}H{x + 78}" stroke="{theme.accent_secondary}" stroke-width="6" stroke-linecap="round"/>',
    ]
    if widget.title:
        parts.append(
            f'<text x="{x + 92}" y="{y + 33}" fill="{theme.muted}" font-family="{FONT_FAMILY}" font-size="12" font-weight="800" letter-spacing="0">{text(widget.title)}</text>',
        )

    renderer = WIDGET_RENDERERS.get(widget.kind, WIDGET_RENDERERS["code"])
    parts.extend(renderer(config, x, y, width))

    parts.append("</g>")
    return "\n".join(parts)
