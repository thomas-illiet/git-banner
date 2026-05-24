from __future__ import annotations

from banner_studio.background_renderer import render_background, render_defs
from banner_studio.models import BannerConfig
from banner_studio.sanitizer import sanitize_inline_svg
from banner_studio.svg_primitives import (
    FONT_FAMILY,
    chip_dot_center_x,
    chip_dot_radius,
    chip_height,
    chip_side_padding,
    chip_text_x,
    chip_width,
    estimated_text_width,
    fit_chip_font_size,
    fit_font_size,
    text,
)
from banner_studio.widget_renderer import render_widget

__all__ = [
    "chip_dot_center_x",
    "chip_dot_radius",
    "chip_side_padding",
    "chip_text_x",
    "chip_width",
    "estimated_text_width",
    "render_banner_svg",
]


def render_banner_svg(config: BannerConfig) -> str:
    """Compose a complete accessible banner SVG from a validated banner config."""
    canvas = config.canvas
    width = canvas.width
    height = canvas.height
    safe_right = width - canvas.safe_margin
    widget_width = config.layout.widget_width
    widget_x = max(width - canvas.safe_margin - widget_width, config.layout.content_x + 520)
    max_text_width = max(260, widget_x - config.layout.content_x - 36)
    title_size = fit_font_size(config.content.title, config.layout.title_size, max_text_width, 30)
    subtitle_size = fit_font_size(
        config.content.subtitle,
        config.layout.subtitle_size,
        max_text_width,
        14,
    )
    title_anchor = "middle" if config.content.alignment == "center" else "start"
    title_x = width // 2 if config.content.alignment == "center" else config.layout.content_x

    parts = [
        (
            f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
            'fill="none" xmlns="http://www.w3.org/2000/svg" role="img" '
            'aria-labelledby="title desc">'
        ),
        f'<title id="title">{text(config.metadata.title)}</title>',
        f'<desc id="desc">{text(config.metadata.description)}</desc>',
        render_defs(config),
        f'<rect width="{width}" height="{height}" rx="{canvas.radius}" fill="url(#bg)"/>',
        render_background(config),
        render_logo(config),
        render_content(config, title_x, title_anchor, title_size, subtitle_size),
        render_chips(config, min(safe_right, widget_x - 28)),
        render_widget(config, widget_x),
        "</svg>",
    ]
    return "\n".join(part for part in parts if part)


def render_logo(config: BannerConfig) -> str:
    """Render the logo tile and delegate the inner mark to the selected logo renderer."""
    logo = config.logo
    layout = config.layout
    size = layout.logo_size
    x = min(layout.logo_x, config.canvas.width - size - 32)
    y = min(layout.logo_y, config.canvas.height - size - 32)
    filter_attr = ' filter="url(#softShadow)"' if config.effects.shadow else ""
    glow_attr = (
        ' filter="url(#softGlow)"'
        if config.effects.glow and not config.effects.shadow
        else filter_attr
    )
    radius = max(12, int(size * 0.16))

    if logo.kind == "jenkins":
        inner = render_jenkins_mark(x, y, size, logo)
    elif logo.kind == "svg" and logo.custom_svg:
        inner = render_custom_svg_logo(x, y, size, logo.custom_svg)
    elif logo.kind == "monogram":
        inner = render_monogram(x, y, size, logo.label, logo.foreground)
    else:
        inner = render_glyph(x, y, size, logo.glyph, logo.foreground, config.theme.accent_primary)

    return (
        f"<g{glow_attr}>"
        f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{radius}" fill="{logo.background}"/>'
        f"{inner}</g>"
    )


def render_jenkins_mark(x: int, y: int, size: int, logo: object) -> str:
    """Render a compact Jenkins-inspired mascot mark inside the logo tile."""
    scale = size / 146
    cx = x + 73 * scale
    return f"""
<circle cx="{cx:.1f}" cy="{y + 55 * scale:.1f}" r="{32 * scale:.1f}" fill="#D1D5DB"/>
<path d="M{x + 40 * scale:.1f} {y + 108 * scale:.1f}C{x + 47 * scale:.1f} {y + 85 * scale:.1f} {x + 60 * scale:.1f} {y + 73 * scale:.1f} {cx:.1f} {y + 73 * scale:.1f}C{x + 86 * scale:.1f} {y + 73 * scale:.1f} {x + 99 * scale:.1f} {y + 85 * scale:.1f} {x + 106 * scale:.1f} {y + 108 * scale:.1f}" stroke="#111827" stroke-width="{14 * scale:.1f}" stroke-linecap="round"/>
<path d="M{x + 49 * scale:.1f} {y + 44 * scale:.1f}C{x + 57 * scale:.1f} {y + 27 * scale:.1f} {x + 89 * scale:.1f} {y + 27 * scale:.1f} {x + 97 * scale:.1f} {y + 44 * scale:.1f}" stroke="#111827" stroke-width="{11 * scale:.1f}" stroke-linecap="round"/>
<path d="M{x + 39 * scale:.1f} {y + 61 * scale:.1f}C{x + 32 * scale:.1f} {y + 71 * scale:.1f} {x + 31 * scale:.1f} {y + 86 * scale:.1f} {x + 39 * scale:.1f} {y + 96 * scale:.1f}" stroke="#E11D48" stroke-width="{10 * scale:.1f}" stroke-linecap="round"/>
<path d="M{x + 107 * scale:.1f} {y + 61 * scale:.1f}C{x + 114 * scale:.1f} {y + 71 * scale:.1f} {x + 115 * scale:.1f} {y + 86 * scale:.1f} {x + 107 * scale:.1f} {y + 96 * scale:.1f}" stroke="#E11D48" stroke-width="{10 * scale:.1f}" stroke-linecap="round"/>
<path d="M{x + 58 * scale:.1f} {y + 118 * scale:.1f}H{x + 88 * scale:.1f}" stroke="#E11D48" stroke-width="{10 * scale:.1f}" stroke-linecap="round"/>"""


def render_custom_svg_logo(x: int, y: int, size: int, svg: str) -> str:
    """Sanitize and scale an uploaded inline SVG into the logo tile."""
    try:
        inline = sanitize_inline_svg(svg)
    except ValueError:
        return render_monogram(x, y, size, "SVG", "#111827")
    min_x, min_y, view_width, view_height = inline.view_box
    scale = (size * 0.62) / max(view_width, view_height, 1)
    tx = x + size * 0.19 - min_x * scale
    ty = y + size * 0.19 - min_y * scale
    return f'<g transform="translate({tx:.1f} {ty:.1f}) scale({scale:.4f})">{inline.body}</g>'


def render_monogram(x: int, y: int, size: int, label: str, color: str) -> str:
    """Render a short uppercase text mark centered inside the logo tile."""
    label_text = text(label[:4].upper())
    font_size = max(30, int(size * 0.34))
    return (
        f'<text x="{x + size / 2:.1f}" y="{y + size / 2 + font_size * 0.34:.1f}" '
        f'fill="{color}" font-family="{FONT_FAMILY}" font-size="{font_size}" font-weight="900" '
        f'text-anchor="middle" letter-spacing="0">{label_text}</text>'
    )


def render_glyph(x: int, y: int, size: int, glyph: str, color: str, accent: str) -> str:
    """Render one of the built-in line glyphs for the logo tile."""
    cx = x + size / 2
    cy = y + size / 2
    stroke = max(5, int(size * 0.055))
    glyphs = {
        "cloud": f'<path d="M{cx - 43:.1f} {cy + 18:.1f}H{cx + 42:.1f}C{cx + 62:.1f} {cy + 18:.1f} {cx + 64:.1f} {cy - 18:.1f} {cx + 36:.1f} {cy - 16:.1f}C{cx + 26:.1f} {cy - 50:.1f} {cx - 26:.1f} {cy - 44:.1f} {cx - 30:.1f} {cy - 11:.1f}C{cx - 58:.1f} {cy - 10:.1f} {cx - 62:.1f} {cy + 18:.1f} {cx - 43:.1f} {cy + 18:.1f}Z"/>',
        "database": f'<ellipse cx="{cx:.1f}" cy="{cy - 32:.1f}" rx="44" ry="16"/><path d="M{cx - 44:.1f} {cy - 32:.1f}V{cy + 32:.1f}C{cx - 44:.1f} {cy + 53:.1f} {cx + 44:.1f} {cy + 53:.1f} {cx + 44:.1f} {cy + 32:.1f}V{cy - 32:.1f}"/><path d="M{cx - 44:.1f} {cy:.1f}C{cx - 44:.1f} {cy + 20:.1f} {cx + 44:.1f} {cy + 20:.1f} {cx + 44:.1f} {cy:.1f}"/>',
        "shield": f'<path d="M{cx:.1f} {cy - 52:.1f}L{cx + 48:.1f} {cy - 31:.1f}V{cy + 8:.1f}C{cx + 48:.1f} {cy + 38:.1f} {cx + 23:.1f} {cy + 55:.1f} {cx:.1f} {cy + 64:.1f}C{cx - 23:.1f} {cy + 55:.1f} {cx - 48:.1f} {cy + 38:.1f} {cx - 48:.1f} {cy + 8:.1f}V{cy - 31:.1f}L{cx:.1f} {cy - 52:.1f}Z"/>',
        "terminal": f'<path d="M{cx - 48:.1f} {cy - 42:.1f}H{cx + 48:.1f}V{cy + 42:.1f}H{cx - 48:.1f}Z"/><path d="M{cx - 26:.1f} {cy - 10:.1f}L{cx - 8:.1f} {cy:.1f}L{cx - 26:.1f} {cy + 10:.1f}"/><path d="M{cx + 2:.1f} {cy + 14:.1f}H{cx + 28:.1f}"/>',
        "docs": f'<path d="M{cx - 34:.1f} {cy - 52:.1f}H{cx + 20:.1f}L{cx + 42:.1f} {cy - 30:.1f}V{cy + 54:.1f}H{cx - 34:.1f}Z"/><path d="M{cx + 18:.1f} {cy - 52:.1f}V{cy - 28:.1f}H{cx + 42:.1f}"/><path d="M{cx - 16:.1f} {cy - 4:.1f}H{cx + 20:.1f}"/><path d="M{cx - 16:.1f} {cy + 18:.1f}H{cx + 24:.1f}"/>',
        "mobile": f'<rect x="{cx - 30:.1f}" y="{cy - 56:.1f}" width="60" height="112" rx="13"/><circle cx="{cx:.1f}" cy="{cy + 38:.1f}" r="4" fill="{accent}" stroke="none"/>',
        "rocket": f'<path d="M{cx + 44:.1f} {cy - 48:.1f}C{cx - 5:.1f} {cy - 44:.1f} {cx - 34:.1f} {cy - 12:.1f} {cx - 40:.1f} {cy + 38:.1f}C{cx + 10:.1f} {cy + 32:.1f} {cx + 42:.1f} {cy + 3:.1f} {cx + 44:.1f} {cy - 48:.1f}Z"/><circle cx="{cx + 15:.1f}" cy="{cy - 18:.1f}" r="11" fill="{accent}" stroke="none"/>',
        "chart": f'<path d="M{cx - 50:.1f} {cy + 50:.1f}H{cx + 54:.1f}"/><rect x="{cx - 39:.1f}" y="{cy - 4:.1f}" width="20" height="54" rx="5"/><rect x="{cx - 5:.1f}" y="{cy - 34:.1f}" width="20" height="84" rx="5"/><rect x="{cx + 29:.1f}" y="{cy - 18:.1f}" width="20" height="68" rx="5"/>',
        "lock": f'<rect x="{cx - 43:.1f}" y="{cy - 4:.1f}" width="86" height="58" rx="12"/><path d="M{cx - 26:.1f} {cy - 4:.1f}V{cy - 24:.1f}C{cx - 26:.1f} {cy - 58:.1f} {cx + 26:.1f} {cy - 58:.1f} {cx + 26:.1f} {cy - 24:.1f}V{cy - 4:.1f}"/>',
        "git": f'<path d="M{cx - 44:.1f} {cy - 44:.1f}L{cx + 44:.1f} {cy + 44:.1f}"/><circle cx="{cx - 42:.1f}" cy="{cy - 42:.1f}" r="15"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="15"/><circle cx="{cx + 43:.1f}" cy="{cy + 43:.1f}" r="15"/><path d="M{cx:.1f} {cy:.1f}V{cy - 42:.1f}H{cx + 36:.1f}"/>',
        "package": f'<path d="M{cx:.1f} {cy - 58:.1f}L{cx + 50:.1f} {cy - 30:.1f}V{cy + 30:.1f}L{cx:.1f} {cy + 58:.1f}L{cx - 50:.1f} {cy + 30:.1f}V{cy - 30:.1f}Z"/><path d="M{cx - 50:.1f} {cy - 30:.1f}L{cx:.1f} {cy:.1f}L{cx + 50:.1f} {cy - 30:.1f}"/><path d="M{cx:.1f} {cy:.1f}V{cy + 58:.1f}"/><path d="M{cx - 24:.1f} {cy - 44:.1f}L{cx + 26:.1f} {cy - 14:.1f}"/>',
        "globe": f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="54"/><path d="M{cx - 54:.1f} {cy:.1f}H{cx + 54:.1f}"/><path d="M{cx:.1f} {cy - 54:.1f}C{cx - 30:.1f} {cy - 22:.1f} {cx - 30:.1f} {cy + 22:.1f} {cx:.1f} {cy + 54:.1f}C{cx + 30:.1f} {cy + 22:.1f} {cx + 30:.1f} {cy - 22:.1f} {cx:.1f} {cy - 54:.1f}Z"/><path d="M{cx - 42:.1f} {cy - 28:.1f}H{cx + 42:.1f}M{cx - 42:.1f} {cy + 28:.1f}H{cx + 42:.1f}"/>',
        "flag": f'<path d="M{cx - 34:.1f} {cy + 56:.1f}V{cy - 54:.1f}"/><path d="M{cx - 34:.1f} {cy - 48:.1f}H{cx + 44:.1f}L{cx + 30:.1f} {cy - 18:.1f}L{cx + 44:.1f} {cy + 12:.1f}H{cx - 34:.1f}"/><path d="M{cx - 34:.1f} {cy + 56:.1f}H{cx + 28:.1f}"/>',
        "mail": f'<rect x="{cx - 54:.1f}" y="{cy - 38:.1f}" width="108" height="76" rx="14"/><path d="M{cx - 48:.1f} {cy - 28:.1f}L{cx:.1f} {cy + 10:.1f}L{cx + 48:.1f} {cy - 28:.1f}"/><path d="M{cx - 40:.1f} {cy + 30:.1f}L{cx - 10:.1f} {cy + 4:.1f}M{cx + 40:.1f} {cy + 30:.1f}L{cx + 10:.1f} {cy + 4:.1f}"/>',
        "cpu": f'<rect x="{cx - 42:.1f}" y="{cy - 42:.1f}" width="84" height="84" rx="14"/><rect x="{cx - 18:.1f}" y="{cy - 18:.1f}" width="36" height="36" rx="8"/><path d="M{cx - 62:.1f} {cy - 24:.1f}H{cx - 42:.1f}M{cx - 62:.1f} {cy:.1f}H{cx - 42:.1f}M{cx - 62:.1f} {cy + 24:.1f}H{cx - 42:.1f}M{cx + 42:.1f} {cy - 24:.1f}H{cx + 62:.1f}M{cx + 42:.1f} {cy:.1f}H{cx + 62:.1f}M{cx + 42:.1f} {cy + 24:.1f}H{cx + 62:.1f}M{cx - 24:.1f} {cy - 62:.1f}V{cy - 42:.1f}M{cx:.1f} {cy - 62:.1f}V{cy - 42:.1f}M{cx + 24:.1f} {cy - 62:.1f}V{cy - 42:.1f}M{cx - 24:.1f} {cy + 42:.1f}V{cy + 62:.1f}M{cx:.1f} {cy + 42:.1f}V{cy + 62:.1f}M{cx + 24:.1f} {cy + 42:.1f}V{cy + 62:.1f}"/>',
        "map": f'<path d="M{cx - 52:.1f} {cy - 36:.1f}L{cx - 18:.1f} {cy - 52:.1f}L{cx + 18:.1f} {cy - 36:.1f}L{cx + 52:.1f} {cy - 52:.1f}V{cy + 36:.1f}L{cx + 18:.1f} {cy + 52:.1f}L{cx - 18:.1f} {cy + 36:.1f}L{cx - 52:.1f} {cy + 52:.1f}Z"/><path d="M{cx - 18:.1f} {cy - 52:.1f}V{cy + 36:.1f}M{cx + 18:.1f} {cy - 36:.1f}V{cy + 52:.1f}"/><circle cx="{cx + 18:.1f}" cy="{cy - 2:.1f}" r="8" fill="{accent}" stroke="none"/>',
        "audio": f'<path d="M{cx - 54:.1f} {cy + 20:.1f}H{cx - 28:.1f}L{cx + 14:.1f} {cy + 54:.1f}V{cy - 54:.1f}L{cx - 28:.1f} {cy - 20:.1f}H{cx - 54:.1f}Z"/><path d="M{cx + 34:.1f} {cy - 28:.1f}C{cx + 52:.1f} {cy - 12:.1f} {cx + 52:.1f} {cy + 12:.1f} {cx + 34:.1f} {cy + 28:.1f}M{cx + 48:.1f} {cy - 48:.1f}C{cx + 76:.1f} {cy - 22:.1f} {cx + 76:.1f} {cy + 22:.1f} {cx + 48:.1f} {cy + 48:.1f}"/>',
        "book": f'<path d="M{cx - 52:.1f} {cy - 48:.1f}H{cx - 8:.1f}C{cx + 4:.1f} {cy - 48:.1f} {cx + 10:.1f} {cy - 40:.1f} {cx + 10:.1f} {cy - 28:.1f}V{cy + 52:.1f}C{cx + 4:.1f} {cy + 42:.1f} {cx - 8:.1f} {cy + 38:.1f} {cx - 22:.1f} {cy + 38:.1f}H{cx - 52:.1f}Z"/><path d="M{cx + 10:.1f} {cy - 28:.1f}C{cx + 10:.1f} {cy - 40:.1f} {cx + 16:.1f} {cy - 48:.1f} {cx + 28:.1f} {cy - 48:.1f}H{cx + 52:.1f}V{cy + 38:.1f}H{cx + 28:.1f}C{cx + 14:.1f} {cy + 38:.1f} {cx + 12:.1f} {cy + 42:.1f} {cx + 10:.1f} {cy + 52:.1f}"/>',
        "robot": f'<rect x="{cx - 48:.1f}" y="{cy - 30:.1f}" width="96" height="76" rx="18"/><path d="M{cx:.1f} {cy - 30:.1f}V{cy - 58:.1f}"/><circle cx="{cx:.1f}" cy="{cy - 62:.1f}" r="7" fill="{accent}" stroke="none"/><circle cx="{cx - 22:.1f}" cy="{cy + 2:.1f}" r="7" fill="{accent}" stroke="none"/><circle cx="{cx + 22:.1f}" cy="{cy + 2:.1f}" r="7" fill="{accent}" stroke="none"/><path d="M{cx - 20:.1f} {cy + 28:.1f}H{cx + 20:.1f}M{cx - 60:.1f} {cy - 2:.1f}H{cx - 48:.1f}M{cx + 48:.1f} {cy - 2:.1f}H{cx + 60:.1f}"/>',
        "coffee": f'<path d="M{cx - 46:.1f} {cy - 20:.1f}H{cx + 30:.1f}V{cy + 26:.1f}C{cx + 30:.1f} {cy + 46:.1f} {cx - 46:.1f} {cy + 46:.1f} {cx - 46:.1f} {cy + 26:.1f}Z"/><path d="M{cx + 30:.1f} {cy - 8:.1f}H{cx + 48:.1f}C{cx + 66:.1f} {cy - 8:.1f} {cx + 66:.1f} {cy + 22:.1f} {cx + 48:.1f} {cy + 22:.1f}H{cx + 30:.1f}"/><path d="M{cx - 24:.1f} {cy - 44:.1f}V{cy - 64:.1f}M{cx:.1f} {cy - 44:.1f}V{cy - 64:.1f}M{cx + 24:.1f} {cy - 44:.1f}V{cy - 64:.1f}M{cx - 58:.1f} {cy + 58:.1f}H{cx + 54:.1f}"/>',
        "branch": f'<circle cx="{cx - 38:.1f}" cy="{cy - 42:.1f}" r="16"/><circle cx="{cx + 38:.1f}" cy="{cy:.1f}" r="16"/><circle cx="{cx - 38:.1f}" cy="{cy + 42:.1f}" r="16"/><path d="M{cx - 22:.1f} {cy - 42:.1f}C{cx + 4:.1f} {cy - 42:.1f} {cx + 4:.1f} {cy:.1f} {cx + 22:.1f} {cy:.1f}"/><path d="M{cx - 38:.1f} {cy - 26:.1f}V{cy + 26:.1f}"/><path d="M{cx - 22:.1f} {cy + 42:.1f}C{cx + 4:.1f} {cy + 42:.1f} {cx + 4:.1f} {cy:.1f} {cx + 22:.1f} {cy:.1f}"/>',
    }
    body = glyphs.get(
        glyph,
        f'<path d="M{cx - 46:.1f} {cy - 42:.1f}H{cx + 46:.1f}V{cy + 42:.1f}H{cx - 46:.1f}Z"/><path d="M{cx - 20:.1f} {cy - 12:.1f}L{cx:.1f} {cy - 28:.1f}L{cx + 20:.1f} {cy - 12:.1f}V{cy + 34:.1f}H{cx - 20:.1f}Z"/>',
    )
    return f'<g fill="none" stroke="{color}" stroke-width="{stroke}" stroke-linecap="round" stroke-linejoin="round">{body}</g>'


def render_content(
    config: BannerConfig,
    title_x: int,
    title_anchor: str,
    title_size: int,
    subtitle_size: int,
) -> str:
    """Render eyebrow, title, and subtitle with collision-safe vertical spacing."""
    theme = config.theme
    layout = config.layout
    title_y = layout.title_y
    if config.content.eyebrow:
        title_y += max(18, int(title_size * 0.26))

    pieces: list[str] = ["<g>"]
    if config.content.eyebrow:
        pieces.append(
            f'<text x="{title_x}" y="{layout.title_y - title_size * 0.68:.1f}" fill="{theme.accent_tertiary}" '
            f'font-family="{FONT_FAMILY}" font-size="{max(13, subtitle_size - 5)}" font-weight="800" '
            f'text-anchor="{title_anchor}" letter-spacing="0">{text(config.content.eyebrow)}</text>',
        )
    pieces.append(
        f'<text x="{title_x}" y="{title_y}" fill="{theme.text}" font-family="{FONT_FAMILY}" '
        f'font-size="{title_size}" font-weight="800" text-anchor="{title_anchor}" letter-spacing="0">'
        f"{text(config.content.title)}</text>",
    )
    pieces.append(
        f'<text x="{title_x + (4 if title_anchor == "start" else 0)}" y="{layout.subtitle_y}" '
        f'fill="{theme.muted}" font-family="{FONT_FAMILY}" font-size="{subtitle_size}" font-weight="500" '
        f'text-anchor="{title_anchor}" letter-spacing="0">{text(config.content.subtitle)}</text>',
    )
    pieces.append("</g>")
    return "\n".join(pieces)


def render_chips(config: BannerConfig, safe_right: int) -> str:
    """Render bounded chip rows while preserving dot and text padding."""
    if not config.chips:
        return ""
    layout = config.layout
    theme = config.theme
    start_x = layout.content_x
    safe_right = max(start_x + 112, safe_right)
    row_width = safe_right - start_x
    x = start_x
    y = layout.chip_y
    height = chip_height(layout.chip_size)
    gap = 16
    row_gap = 10
    max_rows = 2
    row = 0
    rows: list[str] = []

    for chip in config.chips[:8]:
        width = min(chip_width(chip, layout.chip_size), row_width)
        if x > start_x and x + width > safe_right:
            row += 1
            if row >= max_rows:
                break
            x = start_x
            y += height + row_gap
            if y + height > config.canvas.height - config.canvas.safe_margin / 2:
                break
        text_x = chip_text_x(layout.chip_size)
        font_size = fit_chip_font_size(
            chip.label,
            layout.chip_size,
            max(24, width - text_x - chip_side_padding(layout.chip_size)),
        )
        rows.append(
            f"""<g transform="translate({x} {y})">
  <rect x="0" y="0" width="{width}" height="{height}" rx="{height // 2}" fill="{theme.background_from}" stroke="{theme.stroke}"/>
  <circle cx="{chip_dot_center_x(layout.chip_size)}" cy="{height // 2}" r="{chip_dot_radius(layout.chip_size)}" fill="{chip.color}"/>
  <text x="{text_x}" y="{height // 2}" fill="{theme.panel_text}" font-family="{FONT_FAMILY}" font-size="{font_size}" font-weight="700" dominant-baseline="middle" letter-spacing="0">{text(chip.label)}</text>
</g>""",
        )
        x += width + gap
    return "\n".join(rows)
