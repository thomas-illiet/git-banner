from __future__ import annotations

from banner_studio.models import BannerConfig
from banner_studio.svg_primitives import FONT_FAMILY, text
from banner_studio.widgets.core import (
    render_activity_widget,
    render_calendar_widget,
    render_checklist_widget,
    render_code_widget,
    render_coverage_widget,
    render_dependencies_widget,
    render_deploy_widget,
    render_flow_widget,
    render_globe_widget,
    render_heatmap_widget,
    render_packages_widget,
    render_pipeline_widget,
    render_queue_widget,
    render_radar_widget,
    render_release_widget,
    render_scorecard_widget,
    render_slo_widget,
    render_sparkline_widget,
    render_stats_widget,
    render_terminal_widget,
    render_timeline_widget,
)
from banner_studio.widgets.infra import (
    render_backups_widget,
    render_cache_widget,
    render_canary_widget,
    render_capacity_widget,
    render_cluster_widget,
    render_containers_widget,
    render_cost_widget,
    render_cron_widget,
    render_dns_widget,
    render_firewall_widget,
    render_gateway_widget,
    render_incidents_widget,
    render_latency_widget,
    render_logs_widget,
    render_migrations_widget,
    render_replicas_widget,
    render_rollback_widget,
    render_secrets_widget,
    render_traces_widget,
    render_traffic_widget,
)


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

    if widget.kind == "pipeline":
        parts.extend(render_pipeline_widget(config, x, y, width))
    elif widget.kind == "stats":
        parts.extend(render_stats_widget(config, x, y, width))
    elif widget.kind == "radar":
        parts.extend(render_radar_widget(config, x, y, width))
    elif widget.kind == "terminal":
        parts.extend(render_terminal_widget(config, x, y))
    elif widget.kind == "checklist":
        parts.extend(render_checklist_widget(config, x, y))
    elif widget.kind == "timeline":
        parts.extend(render_timeline_widget(config, x, y))
    elif widget.kind == "sparkline":
        parts.extend(render_sparkline_widget(config, x, y, width))
    elif widget.kind == "coverage":
        parts.extend(render_coverage_widget(config, x, y, width))
    elif widget.kind == "dependencies":
        parts.extend(render_dependencies_widget(config, x, y, width))
    elif widget.kind == "release":
        parts.extend(render_release_widget(config, x, y, width))
    elif widget.kind == "deploy":
        parts.extend(render_deploy_widget(config, x, y, width))
    elif widget.kind == "activity":
        parts.extend(render_activity_widget(config, x, y, width))
    elif widget.kind == "slo":
        parts.extend(render_slo_widget(config, x, y, width))
    elif widget.kind == "packages":
        parts.extend(render_packages_widget(config, x, y, width))
    elif widget.kind == "scorecard":
        parts.extend(render_scorecard_widget(config, x, y, width))
    elif widget.kind == "globe":
        parts.extend(render_globe_widget(config, x, y, width))
    elif widget.kind == "queue":
        parts.extend(render_queue_widget(config, x, y, width))
    elif widget.kind == "calendar":
        parts.extend(render_calendar_widget(config, x, y, width))
    elif widget.kind == "heatmap":
        parts.extend(render_heatmap_widget(config, x, y, width))
    elif widget.kind == "flow":
        parts.extend(render_flow_widget(config, x, y, width))
    elif widget.kind == "incidents":
        parts.extend(render_incidents_widget(config, x, y, width))
    elif widget.kind == "latency":
        parts.extend(render_latency_widget(config, x, y, width))
    elif widget.kind == "logs":
        parts.extend(render_logs_widget(config, x, y, width))
    elif widget.kind == "traces":
        parts.extend(render_traces_widget(config, x, y, width))
    elif widget.kind == "cluster":
        parts.extend(render_cluster_widget(config, x, y, width))
    elif widget.kind == "containers":
        parts.extend(render_containers_widget(config, x, y, width))
    elif widget.kind == "secrets":
        parts.extend(render_secrets_widget(config, x, y, width))
    elif widget.kind == "firewall":
        parts.extend(render_firewall_widget(config, x, y, width))
    elif widget.kind == "canary":
        parts.extend(render_canary_widget(config, x, y, width))
    elif widget.kind == "rollback":
        parts.extend(render_rollback_widget(config, x, y, width))
    elif widget.kind == "migrations":
        parts.extend(render_migrations_widget(config, x, y, width))
    elif widget.kind == "backups":
        parts.extend(render_backups_widget(config, x, y, width))
    elif widget.kind == "cron":
        parts.extend(render_cron_widget(config, x, y, width))
    elif widget.kind == "cache":
        parts.extend(render_cache_widget(config, x, y, width))
    elif widget.kind == "dns":
        parts.extend(render_dns_widget(config, x, y, width))
    elif widget.kind == "gateway":
        parts.extend(render_gateway_widget(config, x, y, width))
    elif widget.kind == "cost":
        parts.extend(render_cost_widget(config, x, y, width))
    elif widget.kind == "capacity":
        parts.extend(render_capacity_widget(config, x, y, width))
    elif widget.kind == "traffic":
        parts.extend(render_traffic_widget(config, x, y, width))
    elif widget.kind == "replicas":
        parts.extend(render_replicas_widget(config, x, y, width))
    else:
        parts.extend(render_code_widget(config, x, y))

    parts.append("</g>")
    return "\n".join(parts)
