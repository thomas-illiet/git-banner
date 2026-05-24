from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text
from banner_studio.widgets.layout import body_center_y, body_top, fitted_radius


def render_code_widget(config: BannerConfig, x: int, y: int) -> list[str]:
    """Render code-like horizontal strokes for the default widget body."""
    lines = config.right_widget.lines or ["build:", "  docker", "  release"]
    colors = [config.theme.panel_text, config.theme.stroke, config.theme.accent_primary]
    return [
        f'<path d="M{x + 36} {y + 76 + index * 30}H{x + 36 + min(112, 18 + len(line) * 8)}" stroke="{colors[index % len(colors)]}" stroke-width="8" stroke-linecap="round"/>'
        for index, line in enumerate(lines[:4])
    ]


def render_terminal_widget(config: BannerConfig, x: int, y: int) -> list[str]:
    """Render the terminal widget body as SVG fragments."""
    lines = config.right_widget.lines or ["> npm test", "all presets ok", "svg ready"]
    parts: list[str] = []
    for index, line in enumerate(lines[:4]):
        color = config.theme.accent_tertiary if index == 0 else config.theme.panel_text
        parts.append(
            f'<text x="{x + 30}" y="{y + 76 + index * 25}" fill="{color}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="14" font-weight="700">{text(line)}</text>',
        )
    return parts


def render_pipeline_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the pipeline widget body as SVG fragments."""
    cy = y + 112
    xs = [x + 38, x + width / 2, x + width - 38]
    parts = [f'<path d="M{xs[0]} {cy}H{xs[2]}" stroke="{config.theme.stroke}" stroke-width="4"/>']
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    for index, value in enumerate(xs):
        parts.append(f'<circle cx="{value:.1f}" cy="{cy}" r="17" fill="{colors[index]}"/>')
        parts.append(
            f'<circle cx="{value:.1f}" cy="{cy}" r="7" fill="{config.theme.panel_text}" opacity="0.9"/>',
        )
    return parts


def render_stats_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the stats widget body as SVG fragments."""
    values = [0.42, 0.72, 0.58, 0.88]
    colors = [
        config.theme.accent_primary,
        config.theme.accent_secondary,
        config.theme.accent_tertiary,
        config.theme.panel_text,
    ]
    parts: list[str] = []
    for index, value in enumerate(values):
        line_y = y + 74 + index * 24
        parts.append(
            f'<path d="M{x + 32} {line_y}H{x + width - 34}" stroke="{config.theme.stroke}" stroke-width="8" stroke-linecap="round" opacity="0.5"/>',
        )
        parts.append(
            f'<path d="M{x + 32} {line_y}H{x + 32 + (width - 66) * value:.1f}" stroke="{colors[index]}" stroke-width="8" stroke-linecap="round"/>',
        )
    return parts


def render_radar_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the radar widget body as SVG fragments."""
    cx = x + width / 2
    cy = body_center_y(config, y)
    outer_radius = fitted_radius(config, y, 50, stroke_width=2)
    parts = ['<g fill="none">']
    for radius in (outer_radius * 0.36, outer_radius * 0.66, outer_radius):
        parts.append(
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius:.1f}" stroke="{config.theme.stroke}" stroke-width="2"/>',
        )
    points = [
        (cx, cy - outer_radius * 0.9),
        (cx + outer_radius * 0.78, cy - outer_radius * 0.18),
        (cx + outer_radius * 0.38, cy + outer_radius * 0.62),
        (cx - outer_radius * 0.68, cy + outer_radius * 0.42),
        (cx - outer_radius * 0.58, cy - outer_radius * 0.34),
    ]
    point_str = " ".join(f"{px:.1f},{py:.1f}" for px, py in points)
    parts.append(
        f'<polygon points="{point_str}" fill="{config.theme.accent_tertiary}" fill-opacity="0.22" stroke="{config.theme.accent_tertiary}" stroke-width="3"/>',
    )
    parts.append("</g>")
    return parts


def render_checklist_widget(config: BannerConfig, x: int, y: int) -> list[str]:
    """Render the checklist widget body as SVG fragments."""
    lines = config.right_widget.lines or ["lint", "test", "build"]
    parts: list[str] = []
    for index, line in enumerate(lines[:4]):
        cy = y + 72 + index * 26
        color = [
            config.theme.accent_tertiary,
            config.theme.accent_secondary,
            config.theme.accent_primary,
        ][index % 3]
        parts.append(f'<circle cx="{x + 34}" cy="{cy}" r="9" fill="{color}"/>')
        parts.append(
            f'<path d="M{x + 30} {cy}L{x + 33} {cy + 4}L{x + 40} {cy - 5}" stroke="{config.theme.panel}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
        )
        parts.append(
            f'<text x="{x + 54}" y="{cy + 5}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="13" font-weight="800">{text(line)}</text>'
        )
    return parts


def render_timeline_widget(config: BannerConfig, x: int, y: int) -> list[str]:
    """Render the timeline widget body as SVG fragments."""
    labels = config.right_widget.lines or ["plan", "build", "ship"]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts = [
        f'<path d="M{x + 42} {y + 70}V{y + 154}" stroke="{config.theme.stroke}" stroke-width="4" stroke-linecap="round"/>'
    ]
    for index, label in enumerate(labels[:4]):
        cy = y + 72 + index * 28
        parts.append(f'<circle cx="{x + 42}" cy="{cy}" r="10" fill="{colors[index % 3]}"/>')
        parts.append(
            f'<path d="M{x + 62} {cy}H{x + 140 + index * 12}" stroke="{config.theme.panel_text}" stroke-width="7" stroke-linecap="round" opacity="0.85"/>'
        )
        parts.append(
            f'<text x="{x + 64}" y="{cy - 10}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="10" font-weight="800">{text(label)}</text>'
        )
    return parts


def render_sparkline_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the sparkline widget body as SVG fragments."""
    points = [
        (x + 30, y + 138),
        (x + 58, y + 112),
        (x + 86, y + 122),
        (x + 114, y + 84),
        (x + 142, y + 96),
        (x + width - 32, y + 70),
    ]
    point_str = " ".join(f"{px:.1f},{py:.1f}" for px, py in points)
    return [
        f'<polyline points="{point_str}" fill="none" stroke="{config.theme.accent_tertiary}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<polyline points="{point_str} {x + width - 32},{y + 154} {x + 30},{y + 154}" fill="{config.theme.accent_tertiary}" opacity="0.12"/>',
        *[
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4" fill="{config.theme.accent_secondary}"/>'
            for px, py in points[1::2]
        ],
    ]


def render_coverage_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the coverage widget body as SVG fragments."""
    cx = x + width / 2
    cy = body_center_y(config, y)
    radius = fitted_radius(config, y, 42, stroke_width=12)
    return [
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius:.1f}" fill="none" stroke="{config.theme.stroke}" stroke-width="12" opacity="0.55"/>',
        f'<path d="M{cx - radius:.1f} {cy}A{radius} {radius} 0 1 1 {cx + radius * 0.62:.1f} {cy + radius * 0.78:.1f}" fill="none" stroke="{config.theme.accent_tertiary}" stroke-width="12" stroke-linecap="round"/>',
        f'<text x="{cx:.1f}" y="{cy + 7}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="24" font-weight="900" text-anchor="middle">92%</text>',
        f'<text x="{cx:.1f}" y="{cy + 27}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="10" font-weight="800" text-anchor="middle">coverage</text>',
    ]


def render_dependencies_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the dependencies widget body as SVG fragments."""
    cx = x + width / 2
    cy = body_center_y(config, y)
    radius = fitted_radius(config, y, 48, stroke_width=3)
    nodes = [
        (cx, cy - radius * 0.82, config.theme.accent_tertiary),
        (cx + radius * 0.9, cy - radius * 0.04, config.theme.accent_secondary),
        (cx + radius * 0.48, cy + radius * 0.68, config.theme.panel_text),
        (cx - radius * 0.86, cy + radius * 0.5, config.theme.accent_primary),
        (cx - radius * 0.94, cy - radius * 0.32, config.theme.muted),
    ]
    parts = ['<g stroke-width="3" stroke-linecap="round">']
    for px, py, _color in nodes[1:]:
        parts.append(
            f'<path d="M{cx:.1f} {cy - radius * 0.82:.1f}L{px:.1f} {py:.1f}" stroke="{config.theme.stroke}"/>'
        )
    for px, py, color in nodes:
        parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="12" fill="{color}"/>')
    parts.append("</g>")
    return parts


def render_release_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the release widget body as SVG fragments."""
    return [
        f'<path d="M{x + 32} {y + 78}H{x + width - 40}L{x + width - 22} {y + 102}L{x + width - 40} {y + 126}H{x + 32}Z" fill="{config.theme.accent_secondary}" opacity="0.2" stroke="{config.theme.accent_secondary}" stroke-width="2"/>',
        f'<circle cx="{x + 52}" cy="{y + 102}" r="7" fill="{config.theme.accent_secondary}"/>',
        f'<text x="{x + 72}" y="{y + 108}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="22" font-weight="900">v1.0.0</text>',
        f'<path d="M{x + 40} {y + 148}H{x + width - 34}" stroke="{config.theme.stroke}" stroke-width="8" stroke-linecap="round"/>',
        f'<path d="M{x + 40} {y + 148}H{x + width - 82}" stroke="{config.theme.accent_tertiary}" stroke-width="8" stroke-linecap="round"/>',
    ]


def render_deploy_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the deploy widget body as SVG fragments."""
    stages = [
        ("dev", config.theme.accent_tertiary),
        ("stg", config.theme.accent_secondary),
        ("prod", config.theme.accent_primary),
    ]
    step = (width - 68) / 2
    parts: list[str] = []
    for index, (label, color) in enumerate(stages):
        px = x + 34 + index * step
        parts.append(
            f'<rect x="{px - 16:.1f}" y="{y + 92}" width="32" height="32" rx="8" fill="{color}"/>'
        )
        parts.append(
            f'<text x="{px:.1f}" y="{y + 142}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="11" font-weight="800" text-anchor="middle">{label}</text>'
        )
        if index < 2:
            parts.append(
                f'<path d="M{px + 22:.1f} {y + 108}H{px + step - 22:.1f}" stroke="{config.theme.stroke}" stroke-width="4" stroke-linecap="round"/>'
            )
            parts.append(
                f'<path d="M{px + step - 32:.1f} {y + 100}L{px + step - 22:.1f} {y + 108}L{px + step - 32:.1f} {y + 116}" stroke="{config.theme.stroke}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
            )
    return parts


def render_activity_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the activity widget body as SVG fragments."""
    values = [24, 48, 32, 70, 54, 86, 62, 96]
    colors = [
        config.theme.accent_primary,
        config.theme.accent_secondary,
        config.theme.accent_tertiary,
    ]
    gap = 6
    bar_width = max(8, (width - 70 - gap * (len(values) - 1)) / len(values))
    parts: list[str] = []
    for index, value in enumerate(values):
        bx = x + 34 + index * (bar_width + gap)
        by = y + 154 - value
        parts.append(
            f'<rect x="{bx:.1f}" y="{by}" width="{bar_width:.1f}" height="{value}" rx="4" fill="{colors[index % 3]}"/>'
        )
    return parts


def render_slo_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the slo widget body as SVG fragments."""
    start = x + 32
    end = x + width - 32
    cy = y + 122
    return [
        f'<path d="M{start} {cy}A{(end - start) / 2:.1f} {(end - start) / 2:.1f} 0 0 1 {end} {cy}" fill="none" stroke="{config.theme.stroke}" stroke-width="14" stroke-linecap="round"/>',
        f'<path d="M{start} {cy}A{(end - start) / 2:.1f} {(end - start) / 2:.1f} 0 0 1 {x + width * 0.78:.1f} {y + 72}" fill="none" stroke="{config.theme.accent_tertiary}" stroke-width="14" stroke-linecap="round"/>',
        f'<text x="{x + width / 2:.1f}" y="{y + 132}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="24" font-weight="900" text-anchor="middle">99.9</text>',
        f'<text x="{x + width / 2:.1f}" y="{y + 154}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="10" font-weight="800" text-anchor="middle">SLO</text>',
    ]


def render_packages_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the packages widget body as SVG fragments."""
    box_size = min(38, (config.layout.widget_height - 92) / 2)
    start_x = x + width / 2 - box_size * 1.55
    start_y = body_top(y) + 8
    parts: list[str] = []
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    for row in range(2):
        for col in range(3):
            px = start_x + col * (box_size + 8)
            py = start_y + row * (box_size + 10)
            color = colors[(row + col) % 3]
            parts.append(
                f'<rect x="{px:.1f}" y="{py}" width="{box_size}" height="{box_size}" rx="9" fill="{color}" opacity="0.22" stroke="{color}" stroke-width="2"/>'
            )
            parts.append(
                f'<path d="M{px + 10:.1f} {py + 15}H{px + box_size - 10:.1f}M{px + 10:.1f} {py + 27}H{px + box_size - 14:.1f}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>'
            )
    return parts


def render_scorecard_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the scorecard widget body as SVG fragments."""
    labels = (config.right_widget.lines or ["quality", "speed", "risk"])[:3]
    values = [0.88, 0.72, 0.54]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts: list[str] = []
    card_width = (width - 78) / 3
    for index, label in enumerate(labels):
        px = x + 30 + index * (card_width + 9)
        parts.append(
            f'<rect x="{px:.1f}" y="{y + 74}" width="{card_width:.1f}" height="76" rx="12" fill="{colors[index]}" fill-opacity="0.16" stroke="{colors[index]}" stroke-width="2"/>',
        )
        parts.append(
            f'<text x="{px + card_width / 2:.1f}" y="{y + 108}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="20" font-weight="950" text-anchor="middle">{int(values[index] * 100)}</text>',
        )
        parts.append(
            f'<text x="{px + card_width / 2:.1f}" y="{y + 132}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="9" font-weight="800" text-anchor="middle">{text(label[:9])}</text>',
        )
    return parts


def render_globe_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the globe widget body as SVG fragments."""
    cx = x + width / 2
    cy = body_center_y(config, y)
    radius = fitted_radius(config, y, 46, stroke_width=2)
    parts = [
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius:.1f}" fill="{config.theme.accent_tertiary}" fill-opacity="0.08" stroke="{config.theme.stroke}" stroke-width="2"/>',
        f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{radius:.1f}" ry="{radius * 0.42:.1f}" fill="none" stroke="{config.theme.stroke}" stroke-width="2"/>',
        f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{radius * 0.46:.1f}" ry="{radius:.1f}" fill="none" stroke="{config.theme.stroke}" stroke-width="2"/>',
        f'<path d="M{cx - radius:.1f} {cy:.1f}H{cx + radius:.1f}" stroke="{config.theme.stroke}" stroke-width="2"/>',
    ]
    points = [
        (cx - radius * 0.62, cy - radius * 0.34),
        (cx + radius * 0.76, cy - radius * 0.18),
        (cx + radius * 0.26, cy + radius * 0.58),
        (cx - radius * 0.82, cy + radius * 0.3),
    ]
    for index, (px, py) in enumerate(points):
        color = [
            config.theme.accent_tertiary,
            config.theme.accent_secondary,
            config.theme.accent_primary,
        ][index % 3]
        parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="{color}"/>')
    return parts


def render_queue_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the queue widget body as SVG fragments."""
    lines = (config.right_widget.lines or ["queued", "running", "done"])[:4]
    colors = [
        config.theme.accent_primary,
        config.theme.accent_secondary,
        config.theme.accent_tertiary,
        config.theme.panel_text,
    ]
    parts: list[str] = []
    for index, line in enumerate(lines):
        row_y = y + 70 + index * 24
        parts.append(
            f'<rect x="{x + 30}" y="{row_y}" width="{width - 60}" height="18" rx="9" fill="{config.theme.stroke}" opacity="0.28"/>',
        )
        parts.append(
            f'<circle cx="{x + 42}" cy="{row_y + 9}" r="5" fill="{colors[index % len(colors)]}"/>'
        )
        parts.append(
            f'<text x="{x + 56}" y="{row_y + 13}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="10" font-weight="800">{text(line[:18])}</text>',
        )
        parts.append(
            f'<path d="M{x + width - 78} {row_y + 9}H{x + width - 38}" stroke="{colors[index % len(colors)]}" stroke-width="5" stroke-linecap="round"/>',
        )
    return parts


def render_calendar_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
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


def render_heatmap_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the heatmap widget body as SVG fragments."""
    cols = 8
    rows = 5
    gap = 5
    box = min(15, (width - 70 - gap * (cols - 1)) / cols)
    start_x = x + width / 2 - (cols * box + (cols - 1) * gap) / 2
    start_y = body_top(y) + 6
    colors = [
        config.theme.stroke,
        config.theme.accent_primary,
        config.theme.accent_secondary,
        config.theme.accent_tertiary,
    ]
    parts: list[str] = []
    for row in range(rows):
        for col in range(cols):
            intensity = (row * 3 + col * 2 + col // 2) % len(colors)
            opacity = 0.28 + intensity * 0.18
            parts.append(
                f'<rect x="{start_x + col * (box + gap):.1f}" y="{start_y + row * (box + gap):.1f}" width="{box:.1f}" height="{box:.1f}" rx="4" fill="{colors[intensity]}" opacity="{opacity:.2f}"/>',
            )
    return parts


def render_flow_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the flow widget body as SVG fragments."""
    labels = (config.right_widget.lines or ["input", "work", "ship"])[:3]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    cy = y + 112
    step = (width - 80) / 2
    parts: list[str] = []
    for index, label in enumerate(labels):
        px = x + 40 + index * step
        parts.append(
            f'<circle cx="{px:.1f}" cy="{cy}" r="20" fill="{colors[index]}" fill-opacity="0.2" stroke="{colors[index]}" stroke-width="3"/>'
        )
        parts.append(f'<circle cx="{px:.1f}" cy="{cy}" r="7" fill="{colors[index]}"/>')
        parts.append(
            f'<text x="{px:.1f}" y="{cy + 42}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="10" font-weight="800" text-anchor="middle">{text(label[:9])}</text>',
        )
        if index < len(labels) - 1:
            next_x = x + 40 + (index + 1) * step
            parts.append(
                f'<path d="M{px + 24:.1f} {cy}H{next_x - 24:.1f}" stroke="{config.theme.stroke}" stroke-width="4" stroke-linecap="round"/>'
            )
            parts.append(
                f'<path d="M{next_x - 34:.1f} {cy - 8}L{next_x - 24:.1f} {cy}L{next_x - 34:.1f} {cy + 8}" stroke="{config.theme.stroke}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
            )
    return parts
