from __future__ import annotations

from banner_studio.models import BannerConfig

BODY_TOP_OFFSET = 62
BODY_BOTTOM_PADDING = 20


def body_top(y: int) -> float:
    """Return the first comfortable y-coordinate below the widget header."""
    return y + BODY_TOP_OFFSET


def body_bottom(config: BannerConfig, y: int) -> float:
    """Return the lowest comfortable y-coordinate above the widget border."""
    return y + config.layout.widget_height - BODY_BOTTOM_PADDING


def body_center_y(config: BannerConfig, y: int) -> float:
    """Return the vertical center of the usable widget body area."""
    return (body_top(y) + body_bottom(config, y)) / 2


def fitted_radius(
    config: BannerConfig,
    y: int,
    preferred: float,
    *,
    min_radius: float = 24,
    stroke_width: float = 0,
) -> float:
    """Clamp circular widgets so strokes keep a clean bottom margin."""
    usable_height = body_bottom(config, y) - body_top(y) - stroke_width
    return max(min_radius, min(preferred, usable_height / 2))
