from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import scale_path


def render_defs(config: BannerConfig) -> str:
    """Render shared SVG definitions such as gradients, shadows, glow, and noise."""
    theme = config.theme
    noise = ""
    if config.effects.noise:
        noise = """
    <filter id="paperNoise" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="2" stitchTiles="stitch"/>
      <feColorMatrix type="saturate" values="0"/>
      <feComponentTransfer>
        <feFuncA type="table" tableValues="0 0.08"/>
      </feComponentTransfer>
    </filter>"""

    return f"""  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="{config.canvas.width}" y2="{config.canvas.height}" gradientUnits="userSpaceOnUse">
      <stop stop-color="{theme.background_from}"/>
      <stop offset="0.52" stop-color="{theme.background_mid}"/>
      <stop offset="1" stop-color="{theme.background_to}"/>
    </linearGradient>
    <linearGradient id="accent" x1="156" y1="277" x2="1118" y2="82" gradientUnits="userSpaceOnUse">
      <stop stop-color="{theme.accent_primary}"/>
      <stop offset="0.48" stop-color="{theme.accent_secondary}"/>
      <stop offset="1" stop-color="{theme.accent_tertiary}"/>
    </linearGradient>
    <filter id="softShadow" x="-30%" y="-30%" width="160%" height="160%" color-interpolation-filters="sRGB">
      <feDropShadow dx="0" dy="18" stdDeviation="18" flood-color="#020617" flood-opacity="0.38"/>
    </filter>
    <filter id="softGlow" x="-40%" y="-40%" width="180%" height="180%" color-interpolation-filters="sRGB">
      <feDropShadow dx="0" dy="0" stdDeviation="10" flood-color="{theme.accent_tertiary}" flood-opacity="0.42"/>
    </filter>{noise}
  </defs>"""


def render_background(config: BannerConfig) -> str:
    """Render the selected decorative background and optional SVG pattern layers."""
    width = config.canvas.width
    height = config.canvas.height
    theme = config.theme
    parts: list[str] = []

    if config.background.style == "split":
        parts.append(
            f'<path d="M{width * 0.62:.1f} 0H{width}V{height}H{width * 0.48:.1f}Z" fill="{theme.panel}" opacity="0.20"/>',
        )
    elif config.background.style == "orbit":
        parts.append(
            f"""<g opacity="0.22" fill="none" stroke="url(#accent)" stroke-width="2">
  <ellipse cx="{width - 210}" cy="{height / 2:.1f}" rx="168" ry="72" transform="rotate(-18 {width - 210} {height / 2:.1f})"/>
  <ellipse cx="{width - 210}" cy="{height / 2:.1f}" rx="118" ry="48" transform="rotate(24 {width - 210} {height / 2:.1f})"/>
  <circle cx="{width - 86}" cy="{height / 2 - 48:.1f}" r="7" fill="{theme.accent_secondary}" stroke="none"/>
</g>""",
        )
    elif config.background.style == "mesh":
        parts.append(
            f"""<g opacity="0.18" stroke="url(#accent)" stroke-width="2" fill="none">
  <path d="M{width * 0.10:.1f} {height * 0.28:.1f}L{width * 0.32:.1f} {height * 0.18:.1f}L{width * 0.48:.1f} {height * 0.36:.1f}L{width * 0.66:.1f} {height * 0.22:.1f}L{width * 0.88:.1f} {height * 0.35:.1f}"/>
  <path d="M{width * 0.18:.1f} {height * 0.76:.1f}L{width * 0.40:.1f} {height * 0.62:.1f}L{width * 0.58:.1f} {height * 0.78:.1f}L{width * 0.82:.1f} {height * 0.64:.1f}"/>
</g>""",
        )
    elif config.background.style == "aurora":
        parts.append(
            f"""<g opacity="0.24" fill="none" stroke-linecap="round">
  <path d="M{-width * 0.05:.1f} {height * 0.78:.1f}C{width * 0.18:.1f} {height * 0.36:.1f} {width * 0.36:.1f} {height * 0.88:.1f} {width * 0.58:.1f} {height * 0.42:.1f}S{width * 0.90:.1f} {height * 0.40:.1f} {width * 1.05:.1f} {height * 0.10:.1f}" stroke="{theme.accent_tertiary}" stroke-width="{height * 0.20:.1f}" opacity="0.42"/>
  <path d="M{-width * 0.04:.1f} {height * 0.26:.1f}C{width * 0.20:.1f} {height * 0.06:.1f} {width * 0.42:.1f} {height * 0.48:.1f} {width * 0.66:.1f} {height * 0.20:.1f}S{width * 0.92:.1f} {height * 0.42:.1f} {width * 1.04:.1f} {height * 0.22:.1f}" stroke="{theme.accent_secondary}" stroke-width="{height * 0.16:.1f}" opacity="0.36"/>
  <path d="M{width * 0.08:.1f} {height * 0.58:.1f}C{width * 0.34:.1f} {height * 0.32:.1f} {width * 0.54:.1f} {height * 0.70:.1f} {width * 0.86:.1f} {height * 0.46:.1f}" stroke="{theme.accent_primary}" stroke-width="{height * 0.10:.1f}" opacity="0.32"/>
</g>""",
        )
    elif config.background.style == "topo":
        contour_paths = [
            '<g opacity="0.20" fill="none" stroke="url(#accent)" stroke-width="2" stroke-linecap="round">'
        ]
        for index in range(7):
            y = height * 0.18 + index * height * 0.105
            contour_paths.append(
                f'<path d="M{width * 0.05:.1f} {y:.1f}C{width * 0.20:.1f} {y - 44:.1f} {width * 0.32:.1f} {y + 42:.1f} {width * 0.48:.1f} {y - 6:.1f}S{width * 0.76:.1f} {y - 34:.1f} {width * 0.95:.1f} {y + 18:.1f}"/>',
            )
        contour_paths.append("</g>")
        parts.append("\n".join(contour_paths))
    elif config.background.style == "diagonal":
        parts.append(
            f"""<g opacity="0.18">
  <path d="M{width * 0.12:.1f} 0H{width * 0.30:.1f}L{width * 0.02:.1f} {height}H{-width * 0.16:.1f}Z" fill="{theme.accent_tertiary}"/>
  <path d="M{width * 0.54:.1f} 0H{width * 0.72:.1f}L{width * 0.44:.1f} {height}H{width * 0.26:.1f}Z" fill="{theme.accent_secondary}"/>
  <path d="M{width * 0.92:.1f} 0H{width * 1.10:.1f}L{width * 0.82:.1f} {height}H{width * 0.64:.1f}Z" fill="{theme.accent_primary}"/>
  <path d="M0 {height * 0.72:.1f}H{width}V{height}H0Z" fill="{theme.panel}" opacity="0.45"/>
</g>""",
        )
    elif config.background.style == "matrix":
        matrix = ['<g opacity="0.22">']
        cell = max(16, int(width / 58))
        for column in range(0, width + cell, cell * 2):
            for row in range(0, height + cell, cell):
                if (column // cell + row // cell) % 4 == 1:
                    continue
                color = theme.accent_tertiary if (column + row) % 3 else theme.accent_secondary
                matrix.append(
                    f'<rect x="{column}" y="{row}" width="{cell * 0.58:.1f}" height="{max(8, cell * 0.32):.1f}" rx="3" fill="{color}" opacity="{0.18 + ((column + row) % 5) * 0.035:.2f}"/>',
                )
        matrix.append("</g>")
        parts.append("\n".join(matrix))
    elif config.background.style == "constellation":
        nodes = [
            (width * 0.12, height * 0.30),
            (width * 0.24, height * 0.52),
            (width * 0.38, height * 0.24),
            (width * 0.54, height * 0.44),
            (width * 0.68, height * 0.22),
            (width * 0.82, height * 0.52),
            (width * 0.92, height * 0.34),
        ]
        constellation = ['<g opacity="0.28" fill="none" stroke="url(#accent)" stroke-width="2">']
        point_str = " ".join(f"{x:.1f},{y:.1f}" for x, y in nodes)
        constellation.append(
            f'<polyline points="{point_str}" stroke-linecap="round" stroke-linejoin="round"/>'
        )
        for index, (x, y) in enumerate(nodes):
            color = [theme.accent_tertiary, theme.accent_secondary, theme.accent_primary][index % 3]
            constellation.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{5 + index % 3}" fill="{color}" stroke="none"/>'
            )
        constellation.append("</g>")
        parts.append("\n".join(constellation))
    elif config.background.style == "strata":
        strata = ['<g opacity="0.24">']
        colors = [theme.accent_primary, theme.accent_secondary, theme.accent_tertiary, theme.panel]
        for index in range(5):
            y = height * (0.44 + index * 0.085)
            strata.append(
                f'<path d="M0 {y:.1f}C{width * 0.22:.1f} {y - 28:.1f} {width * 0.40:.1f} {y + 26:.1f} {width * 0.62:.1f} {y - 4:.1f}S{width * 0.88:.1f} {y + 24:.1f} {width} {y - 10:.1f}V{height}H0Z" fill="{colors[index % len(colors)]}" opacity="{0.18 + index * 0.045:.2f}"/>',
            )
        strata.append("</g>")
        parts.append("\n".join(strata))

    if config.patterns.wave:
        fill_points = scale_path(
            [(0, 275), (148, 214), (375, 208), (517, 162), (732, 85), (974, 222), (1280, 126)],
            width,
            height,
        )
        stroke_points = scale_path(
            [(0, 292), (180, 221), (432, 226), (580, 178), (792, 122), (1025, 247), (1280, 167)],
            width,
            height,
        )
        parts.append(
            f'<polyline points="{fill_points} {width},{height} 0,{height}" '
            f'fill="url(#accent)" opacity="{config.background.wave_opacity:.2f}"/>',
        )
        parts.append(
            f'<polyline points="{stroke_points}" stroke="url(#accent)" stroke-width="4" '
            'stroke-linecap="round" stroke-linejoin="round" fill="none" opacity="0.86"/>',
        )

    if config.patterns.grid:
        grid = [f'<g opacity="{config.background.grid_opacity:.2f}">']
        horizontal_count = config.background.density
        vertical_count = max(4, config.background.density + 1)
        for index in range(horizontal_count):
            y = 48 + index * ((height - 96) / max(horizontal_count - 1, 1))
            grid.append(
                f'<path d="M{config.canvas.safe_margin} {y:.1f}H{width - config.canvas.safe_margin}" '
                f'stroke="{theme.panel_text}" stroke-width="1"/>',
            )
        for index in range(vertical_count):
            x = config.canvas.safe_margin + index * (
                (width - config.canvas.safe_margin * 2) / max(vertical_count - 1, 1)
            )
            grid.append(
                f'<path d="M{x:.1f} 48V{height - 48}" stroke="{theme.panel_text}" stroke-width="1"/>',
            )
        grid.append("</g>")
        parts.append("\n".join(grid))

    if config.patterns.dots:
        dots = ['<g opacity="0.22">']
        for x in range(config.canvas.safe_margin, width - config.canvas.safe_margin, 70):
            for y in range(56, height - 44, 54):
                if (x + y) % 3 == 0:
                    dots.append(f'<circle cx="{x}" cy="{y}" r="2" fill="{theme.accent_tertiary}"/>')
        dots.append("</g>")
        parts.append("\n".join(dots))

    if config.patterns.circuit:
        parts.append(
            f"""<g opacity="0.28" stroke="{theme.accent_tertiary}" stroke-width="2" fill="none">
  <path d="M{width - 410} 76H{width - 320}V128H{width - 248}"/>
  <path d="M{width - 462} {height - 70}H{width - 360}V{height - 128}H{width - 240}"/>
  <circle cx="{width - 320}" cy="128" r="5" fill="{theme.accent_secondary}" stroke="none"/>
  <circle cx="{width - 360}" cy="{height - 128}" r="5" fill="{theme.accent_primary}" stroke="none"/>
</g>""",
        )

    if config.patterns.rings:
        rings = ['<g opacity="0.22" fill="none" stroke="url(#accent)" stroke-width="2">']
        for radius in (42, 72, 104, 138):
            rings.append(f'<circle cx="{width - 170}" cy="{height / 2:.1f}" r="{radius}"/>')
        rings.append("</g>")
        parts.append("\n".join(rings))

    if config.patterns.scanlines:
        lines = ['<g opacity="0.08">']
        for y in range(0, height, 8):
            lines.append(f'<path d="M0 {y}H{width}" stroke="{theme.panel_text}" stroke-width="1"/>')
        lines.append("</g>")
        parts.append("\n".join(lines))

    if config.effects.noise:
        parts.append(
            f'<rect width="{width}" height="{height}" filter="url(#paperNoise)" opacity="0.5"/>'
        )

    return "\n".join(parts)
