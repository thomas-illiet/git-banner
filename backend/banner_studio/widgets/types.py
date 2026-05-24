from __future__ import annotations

from collections.abc import Callable

from banner_studio.models import BannerConfig

WidgetRenderer = Callable[[BannerConfig, int, int, int], list[str]]
