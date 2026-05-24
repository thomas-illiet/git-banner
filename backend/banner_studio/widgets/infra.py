from __future__ import annotations

import math

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text
from banner_studio.widgets.layout import body_center_y, body_top, fitted_radius


def render_incidents_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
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


def render_latency_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the latency widget body as SVG fragments."""
    bars = [26, 44, 34, 68, 52, 88, 46]
    bar_gap = 6
    bar_width = max(7, (width - 74 - bar_gap * (len(bars) - 1)) / len(bars))
    parts = [
        f'<path d="M{x + 34} {y + 152}H{x + width - 34}" stroke="{config.theme.stroke}" stroke-width="3" stroke-linecap="round"/>',
    ]
    for index, value in enumerate(bars):
        bx = x + 36 + index * (bar_width + bar_gap)
        parts.append(
            f'<rect x="{bx:.1f}" y="{y + 152 - value}" width="{bar_width:.1f}" height="{value}" rx="4" fill="{config.theme.accent_tertiary if index < 5 else config.theme.accent_primary}" opacity="{0.5 + index * 0.06:.2f}"/>'
        )
    parts.append(
        f'<text x="{x + 34}" y="{y + 78}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="19" font-weight="950">p95</text>'
    )
    parts.append(
        f'<text x="{x + 78}" y="{y + 78}" fill="{config.theme.accent_secondary}" font-family="{FONT_FAMILY}" font-size="19" font-weight="950">184ms</text>'
    )
    return parts


def render_logs_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the logs widget body as SVG fragments."""
    lines = (config.right_widget.lines or ["info boot", "warn retry", "200 ok", "tail -f"])[:4]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_tertiary,
        config.theme.panel_text,
    ]
    parts: list[str] = []
    for index, line in enumerate(lines):
        row_y = y + 66 + index * 23
        parts.append(
            f'<rect x="{x + 28}" y="{row_y}" width="{width - 56}" height="17" rx="5" fill="{config.theme.background_from}" opacity="0.55"/>'
        )
        parts.append(
            f'<path d="M{x + 40} {row_y + 9}H{x + 58}" stroke="{colors[index]}" stroke-width="4" stroke-linecap="round"/>'
        )
        parts.append(
            f'<text x="{x + 70}" y="{row_y + 13}" fill="{config.theme.panel_text}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" font-weight="750">{text(line[:20])}</text>'
        )
    return parts


def render_traces_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the traces widget body as SVG fragments."""
    labels = (config.right_widget.lines or ["api", "db", "cache", "queue"])[:4]
    spans = [0.92, 0.58, 0.38, 0.7]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
        config.theme.panel_text,
    ]
    parts: list[str] = []
    for index, label in enumerate(labels):
        row_y = y + 70 + index * 24
        offset = index * 14
        parts.append(
            f'<text x="{x + 30}" y="{row_y + 12}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="9" font-weight="850">{text(label[:7])}</text>'
        )
        parts.append(
            f'<rect x="{x + 78 + offset}" y="{row_y}" width="{max(24, (width - 120 - offset) * spans[index]):.1f}" height="14" rx="7" fill="{colors[index]}" opacity="0.84"/>'
        )
    return parts


def render_cluster_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the cluster widget body as SVG fragments."""
    cx = x + width / 2
    cy = body_center_y(config, y)
    positions = [
        (cx - 54, cy - 32),
        (cx, cy - 46),
        (cx + 54, cy - 32),
        (cx - 42, cy + 32),
        (cx + 42, cy + 32),
        (cx, cy + 6),
    ]
    parts = [
        f'<path d="M{cx - 54:.1f} {cy - 32}L{cx:.1f} {cy + 6}L{cx + 54:.1f} {cy - 32}M{cx - 42:.1f} {cy + 32}L{cx:.1f} {cy + 6}L{cx + 42:.1f} {cy + 32}M{cx:.1f} {cy - 46}L{cx:.1f} {cy + 6}" stroke="{config.theme.stroke}" stroke-width="3" stroke-linecap="round"/>'
    ]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    for index, (px, py) in enumerate(positions):
        parts.append(
            f'<rect x="{px - 13:.1f}" y="{py - 13:.1f}" width="26" height="26" rx="8" fill="{colors[index % 3]}" fill-opacity="0.2" stroke="{colors[index % 3]}" stroke-width="3"/>'
        )
    return parts


def render_containers_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the containers widget body as SVG fragments."""
    labels = (config.right_widget.lines or ["api", "worker", "nginx"])[:3]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts: list[str] = []
    for index, label in enumerate(labels):
        box_y = y + 72 + index * 28
        parts.append(
            f'<rect x="{x + 34 + index * 12}" y="{box_y}" width="{width - 86}" height="21" rx="6" fill="{colors[index]}" fill-opacity="0.18" stroke="{colors[index]}" stroke-width="2"/>'
        )
        parts.append(
            f'<rect x="{x + 46 + index * 12}" y="{box_y + 6}" width="16" height="9" rx="3" fill="{colors[index]}"/>'
        )
        parts.append(
            f'<text x="{x + 72 + index * 12}" y="{box_y + 15}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="10" font-weight="850">{text(label[:12])}</text>'
        )
    return parts


def render_secrets_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the secrets widget body as SVG fragments."""
    cx = x + width / 2
    parts = [
        f'<rect x="{cx - 48:.1f}" y="{y + 86}" width="96" height="68" rx="16" fill="{config.theme.background_from}" stroke="{config.theme.stroke}" stroke-width="2"/>',
        f'<path d="M{cx - 30:.1f} {y + 86}V{y + 74}C{cx - 30:.1f} {y + 50} {cx + 30:.1f} {y + 50} {cx + 30:.1f} {y + 74}V{y + 86}" stroke="{config.theme.accent_tertiary}" stroke-width="8" stroke-linecap="round"/>',
        f'<circle cx="{cx:.1f}" cy="{y + 116}" r="10" fill="{config.theme.accent_secondary}"/>',
        f'<path d="M{cx:.1f} {y + 126}V{y + 142}" stroke="{config.theme.accent_secondary}" stroke-width="7" stroke-linecap="round"/>',
    ]
    for index, label in enumerate((config.right_widget.lines or ["vault", "oidc", "keys"])[:3]):
        parts.append(
            f'<text x="{x + 34 + index * 54}" y="{y + 156}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="9" font-weight="850">{text(label[:6])}</text>'
        )
    return parts


def render_firewall_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the firewall widget body as SVG fragments."""
    colors = [
        config.theme.accent_primary,
        config.theme.accent_secondary,
        config.theme.accent_tertiary,
    ]
    parts: list[str] = []
    for row in range(4):
        for col in range(3):
            brick_w = (width - 86) / 3
            bx = x + 34 + col * (brick_w + 4) + (row % 2) * 8
            by = y + 74 + row * 20
            parts.append(
                f'<rect x="{bx:.1f}" y="{by}" width="{brick_w:.1f}" height="14" rx="4" fill="{config.theme.stroke}" opacity="0.44"/>'
            )
    for index, color in enumerate(colors):
        py = y + 78 + index * 34
        parts.append(
            f'<path d="M{x + width - 36} {py}H{x + width - 86}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>'
        )
        parts.append(
            f'<path d="M{x + width - 76} {py - 7}L{x + width - 86} {py}L{x + width - 76} {py + 7}" stroke="{color}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    return parts


def render_canary_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the canary widget body as SVG fragments."""
    labels = (config.right_widget.lines or ["10%", "35%", "100%"])[:3]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts: list[str] = []
    for index, label in enumerate(labels):
        px = x + 36 + index * ((width - 72) / 3)
        bar_h = 34 + index * 22
        parts.append(
            f'<rect x="{px:.1f}" y="{y + 154 - bar_h}" width="{(width - 94) / 3:.1f}" height="{bar_h}" rx="9" fill="{colors[index]}" fill-opacity="{0.24 + index * 0.18:.2f}" stroke="{colors[index]}" stroke-width="2"/>'
        )
        parts.append(
            f'<text x="{px + (width - 94) / 6:.1f}" y="{y + 174 - bar_h}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="11" font-weight="900" text-anchor="middle">{text(label[:6])}</text>'
        )
    parts.append(
        f'<path d="M{x + 32} {y + 154}H{x + width - 34}" stroke="{config.theme.stroke}" stroke-width="3" stroke-linecap="round"/>'
    )
    return parts


def render_rollback_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the rollback widget body as SVG fragments."""
    cy = y + 114
    return [
        f'<path d="M{x + width - 38} {cy}H{x + 74}A30 30 0 0 1 {x + 74} {cy - 60}H{x + 140}" fill="none" stroke="{config.theme.stroke}" stroke-width="8" stroke-linecap="round"/>',
        f'<path d="M{x + 88} {cy - 72}L{x + 66} {cy - 60}L{x + 88} {cy - 48}" stroke="{config.theme.accent_primary}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<circle cx="{x + width - 46}" cy="{cy}" r="12" fill="{config.theme.accent_secondary}"/>',
        f'<circle cx="{x + 74}" cy="{cy}" r="12" fill="{config.theme.accent_primary}"/>',
        f'<text x="{x + width / 2:.1f}" y="{y + 154}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="12" font-weight="900" text-anchor="middle">rollback ready</text>',
    ]


def render_migrations_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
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


def render_backups_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the backups widget body as SVG fragments."""
    parts: list[str] = []
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    for index in range(3):
        px = x + 42 + index * 28
        py = y + 88 - index * 12
        parts.append(
            f'<rect x="{px}" y="{py}" width="{width - 112}" height="58" rx="13" fill="{colors[index]}" fill-opacity="0.14" stroke="{colors[index]}" stroke-width="2"/>'
        )
    parts.append(
        f'<path d="M{x + width - 70} {y + 130}L{x + width - 56} {y + 144}L{x + width - 30} {y + 104}" stroke="{config.theme.accent_tertiary}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    parts.append(
        f'<text x="{x + 40}" y="{y + 158}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="10" font-weight="850">snapshots</text>'
    )
    return parts


def render_cron_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the cron widget body as SVG fragments."""
    cx = x + width / 2
    cy = body_center_y(config, y)
    radius = fitted_radius(config, y, 44, stroke_width=3)
    parts = [
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{radius:.1f}" fill="{config.theme.background_from}" stroke="{config.theme.stroke}" stroke-width="3"/>',
        f'<path d="M{cx:.1f} {cy:.1f}V{cy - radius * 0.62:.1f}M{cx:.1f} {cy:.1f}L{cx + radius * 0.52:.1f} {cy + radius * 0.34:.1f}" stroke="{config.theme.accent_tertiary}" stroke-width="6" stroke-linecap="round"/>',
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="6" fill="{config.theme.accent_secondary}"/>',
    ]
    for angle in range(0, 360, 45):
        rad = math.radians(angle)
        x1 = cx + math.cos(rad) * (radius - 10)
        y1 = cy + math.sin(rad) * (radius - 10)
        x2 = cx + math.cos(rad) * (radius - 4)
        y2 = cy + math.sin(rad) * (radius - 4)
        parts.append(
            f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{config.theme.muted}" stroke-width="2" stroke-linecap="round"/>'
        )
    return parts


def render_cache_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the cache widget body as SVG fragments."""
    labels = (config.right_widget.lines or ["hit", "warm", "miss"])[:3]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts: list[str] = []
    for index, label in enumerate(labels):
        row_y = y + 72 + index * 28
        parts.append(
            f'<rect x="{x + 32}" y="{row_y}" width="{width - 64}" height="20" rx="10" fill="{colors[index]}" fill-opacity="0.16" stroke="{colors[index]}" stroke-width="2"/>'
        )
        parts.append(
            f'<path d="M{x + 48} {row_y + 10}H{x + 48 + (width - 108) * (0.88 - index * 0.22):.1f}" stroke="{colors[index]}" stroke-width="5" stroke-linecap="round"/>'
        )
        parts.append(
            f'<text x="{x + width - 62}" y="{row_y + 14}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="10" font-weight="850">{text(label[:6])}</text>'
        )
    return parts


def render_dns_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the dns widget body as SVG fragments."""
    cx = x + width / 2
    top = y + 74
    leaves = [x + 46, cx, x + width - 46]
    parts = [
        f'<circle cx="{cx:.1f}" cy="{top}" r="16" fill="{config.theme.accent_tertiary}"/>',
        f'<text x="{cx:.1f}" y="{top + 5}" fill="{config.theme.panel}" font-family="{FONT_FAMILY}" font-size="10" font-weight="950" text-anchor="middle">DNS</text>',
    ]
    for index, px in enumerate(leaves):
        color = [
            config.theme.accent_primary,
            config.theme.accent_secondary,
            config.theme.panel_text,
        ][index]
        parts.append(
            f'<path d="M{cx:.1f} {top + 18}L{px:.1f} {y + 132}" stroke="{config.theme.stroke}" stroke-width="3" stroke-linecap="round"/>'
        )
        parts.append(
            f'<rect x="{px - 21:.1f}" y="{y + 128}" width="42" height="26" rx="8" fill="{color}" fill-opacity="0.2" stroke="{color}" stroke-width="2"/>'
        )
    return parts


def render_gateway_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the gateway widget body as SVG fragments."""
    gate_x = x + 42
    gate_y = y + 88
    routes = [y + 78, y + 112, y + 146]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts = [
        f'<rect x="{gate_x}" y="{gate_y}" width="52" height="52" rx="14" fill="{config.theme.accent_tertiary}" fill-opacity="0.16" stroke="{config.theme.accent_tertiary}" stroke-width="3"/>',
        f'<path d="M{x + 28} {y + 114}H{gate_x}" stroke="{config.theme.stroke}" stroke-width="5" stroke-linecap="round"/>',
    ]
    for index, route_y in enumerate(routes):
        parts.append(
            f'<path d="M{gate_x + 58} {y + 114}C{x + width - 112} {y + 114} {x + width - 112} {route_y} {x + width - 42} {route_y}" fill="none" stroke="{colors[index]}" stroke-width="4" stroke-linecap="round"/>'
        )
        parts.append(f'<circle cx="{x + width - 38}" cy="{route_y}" r="7" fill="{colors[index]}"/>')
    return parts


def render_cost_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the cost widget body as SVG fragments."""
    values = [52, 84, 62, 98]
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
        config.theme.panel_text,
    ]
    gap = 8
    bar_width = max(12, (width - 86 - gap * (len(values) - 1)) / len(values))
    parts = [
        f'<text x="{x + 34}" y="{y + 82}" fill="{config.theme.accent_secondary}" font-family="{FONT_FAMILY}" font-size="24" font-weight="950">$42k</text>',
        f'<text x="{x + 104}" y="{y + 82}" fill="{config.theme.muted}" font-family="{FONT_FAMILY}" font-size="10" font-weight="850">monthly</text>',
    ]
    for index, value in enumerate(values):
        bx = x + 36 + index * (bar_width + gap)
        parts.append(
            f'<rect x="{bx:.1f}" y="{y + 154 - value}" width="{bar_width:.1f}" height="{value}" rx="5" fill="{colors[index]}" opacity="0.78"/>'
        )
    return parts


def render_capacity_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the capacity widget body as SVG fragments."""
    cols = 6
    gap = 6
    slot_width = max(12, (width - 70 - gap * (cols - 1)) / cols)
    active = [True, True, True, True, False, False]
    parts: list[str] = []
    for index in range(cols):
        px = x + 34 + index * (slot_width + gap)
        fill = config.theme.accent_tertiary if active[index] else config.theme.stroke
        opacity = "0.84" if active[index] else "0.28"
        parts.append(
            f'<rect x="{px:.1f}" y="{y + 86}" width="{slot_width:.1f}" height="68" rx="8" fill="{fill}" opacity="{opacity}"/>'
        )
    parts.append(
        f'<path d="M{x + 34} {y + 72}H{x + width - 34}" stroke="{config.theme.stroke}" stroke-width="5" stroke-linecap="round"/>'
    )
    parts.append(
        f'<text x="{x + width - 34}" y="{y + 74}" fill="{config.theme.panel_text}" font-family="{FONT_FAMILY}" font-size="12" font-weight="900" text-anchor="end">67%</text>'
    )
    return parts


def render_traffic_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the traffic widget body as SVG fragments."""
    cx = x + width / 2
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    parts: list[str] = []
    for index, color in enumerate(colors):
        offset = index * 18
        parts.append(
            f'<path d="M{x + 34} {y + 142 - offset}C{x + 80} {y + 62 + offset} {x + width - 90} {y + 62 + offset} {x + width - 34} {y + 142 - offset}" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round" opacity="0.88"/>'
        )
    for px, py, color in [
        (x + 34, y + 142, colors[0]),
        (cx, y + 82, colors[1]),
        (x + width - 34, y + 142, colors[2]),
    ]:
        parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="10" fill="{color}"/>')
    return parts


def render_replicas_widget(config: BannerConfig, x: int, y: int, width: int) -> list[str]:
    """Render the replicas widget body as SVG fragments."""
    colors = [
        config.theme.accent_tertiary,
        config.theme.accent_secondary,
        config.theme.accent_primary,
    ]
    box = min(32, (width - 86) / 3)
    start_x = x + width / 2 - (box * 3 + 18 * 2) / 2
    start_y = body_top(y) + 14
    parts: list[str] = []
    for row in range(2):
        for col in range(3):
            index = row * 3 + col
            px = start_x + col * (box + 18)
            py = start_y + row * (box + 14)
            color = colors[index % 3]
            parts.append(
                f'<rect x="{px:.1f}" y="{py:.1f}" width="{box:.1f}" height="{box:.1f}" rx="9" fill="{color}" fill-opacity="0.18" stroke="{color}" stroke-width="2"/>'
            )
            parts.append(
                f'<circle cx="{px + box - 8:.1f}" cy="{py + 8:.1f}" r="4" fill="{config.theme.accent_tertiary if index != 4 else config.theme.accent_primary}"/>'
            )
    return parts
