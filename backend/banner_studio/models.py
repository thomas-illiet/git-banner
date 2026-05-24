from __future__ import annotations

import re
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


def to_camel(value: str) -> str:
    """Convert snake_case model fields to the camelCase API contract."""
    first, *rest = value.split("_")
    return first + "".join(part.capitalize() for part in rest)


class StudioModel(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        extra="forbid",
        populate_by_name=True,
        use_enum_values=True,
    )


HEX_COLOR_RE = re.compile(r"^#[0-9a-fA-F]{3,8}$")
BackgroundStyle = Literal[
    "wave",
    "split",
    "orbit",
    "mesh",
    "aurora",
    "topo",
    "diagonal",
    "matrix",
    "constellation",
    "strata",
]

WidgetKind = Literal[
    "code",
    "pipeline",
    "stats",
    "terminal",
    "radar",
    "checklist",
    "timeline",
    "sparkline",
    "coverage",
    "dependencies",
    "release",
    "deploy",
    "activity",
    "slo",
    "packages",
    "scorecard",
    "globe",
    "queue",
    "calendar",
    "heatmap",
    "flow",
    "incidents",
    "latency",
    "logs",
    "traces",
    "cluster",
    "containers",
    "secrets",
    "firewall",
    "canary",
    "rollback",
    "migrations",
    "backups",
    "cron",
    "cache",
    "dns",
    "gateway",
    "cost",
    "capacity",
    "traffic",
    "replicas",
    "none",
]


class CanvasConfig(StudioModel):
    width: int = Field(default=1280, ge=640, le=2560)
    height: int = Field(default=360, ge=180, le=720)
    radius: int = Field(default=28, ge=0, le=80)
    safe_margin: int = Field(default=84, ge=24, le=180)


class MetadataConfig(StudioModel):
    title: str = Field(default="Git Banner", min_length=1, max_length=96)
    description: str = Field(default="Generated README banner.", max_length=220)


class ContentConfig(StudioModel):
    eyebrow: str = Field(default="", max_length=42)
    title: str = Field(default="Git Banner", min_length=1, max_length=64)
    subtitle: str = Field(default="Generated SVG banner", max_length=120)
    alignment: Literal["left", "center"] = "left"


class ThemeConfig(StudioModel):
    background_from: str = "#111827"
    background_mid: str = "#1F2937"
    background_to: str = "#0F172A"
    accent_primary: str = "#E11D48"
    accent_secondary: str = "#F59E0B"
    accent_tertiary: str = "#38BDF8"
    text: str = "#F9FAFB"
    muted: str = "#CBD5E1"
    panel: str = "#0B1120"
    panel_text: str = "#E5E7EB"
    stroke: str = "#475569"

    @field_validator("*")
    @classmethod
    def validate_hex_color(cls, value: str) -> str:
        """Normalize theme colors and reject non-hex values."""
        if not HEX_COLOR_RE.match(value):
            msg = f"Invalid hex color: {value}"
            raise ValueError(msg)
        return value.upper()


class BackgroundConfig(StudioModel):
    style: BackgroundStyle = "wave"
    wave_opacity: float = Field(default=0.16, ge=0, le=1)
    grid_opacity: float = Field(default=0.16, ge=0, le=1)
    density: int = Field(default=5, ge=2, le=10)


class LayoutConfig(StudioModel):
    logo_x: int = Field(default=94, ge=24, le=900)
    logo_y: int = Field(default=86, ge=24, le=420)
    logo_size: int = Field(default=146, ge=72, le=240)
    content_x: int = Field(default=284, ge=120, le=1200)
    title_y: int = Field(default=150, ge=72, le=420)
    subtitle_y: int = Field(default=203, ge=108, le=520)
    chip_y: int = Field(default=244, ge=130, le=620)
    title_size: int = Field(default=72, ge=30, le=110)
    subtitle_size: int = Field(default=22, ge=14, le=42)
    chip_size: int = Field(default=17, ge=11, le=26)
    widget_width: int = Field(default=210, ge=120, le=340)
    widget_height: int = Field(default=174, ge=100, le=260)


class LogoConfig(StudioModel):
    kind: Literal["jenkins", "glyph", "monogram", "svg"] = "glyph"
    label: str = Field(default="GH", max_length=8)
    glyph: str = Field(default="package", max_length=24)
    background: str = "#F9FAFB"
    foreground: str = "#111827"
    custom_svg: str | None = Field(default=None, max_length=12000)

    @field_validator("background", "foreground")
    @classmethod
    def validate_logo_color(cls, value: str) -> str:
        """Normalize logo colors and reject non-hex values."""
        if not HEX_COLOR_RE.match(value):
            msg = f"Invalid hex color: {value}"
            raise ValueError(msg)
        return value.upper()


class ChipConfig(StudioModel):
    label: str = Field(min_length=1, max_length=26)
    color: str = "#38BDF8"

    @field_validator("color")
    @classmethod
    def validate_chip_color(cls, value: str) -> str:
        """Normalize chip colors and reject non-hex values."""
        if not HEX_COLOR_RE.match(value):
            msg = f"Invalid hex color: {value}"
            raise ValueError(msg)
        return value.upper()


class PatternsConfig(StudioModel):
    grid: bool = True
    wave: bool = True
    dots: bool = False
    circuit: bool = False
    rings: bool = False
    scanlines: bool = False


class EffectsConfig(StudioModel):
    shadow: bool = True
    glow: bool = False
    glass: bool = False
    noise: bool = False


class RightWidgetConfig(StudioModel):
    kind: WidgetKind = "code"
    title: str = Field(default="preview", max_length=32)
    lines: list[str] = Field(default_factory=list, max_length=5)


class BannerConfig(StudioModel):
    canvas: CanvasConfig = Field(default_factory=CanvasConfig)
    metadata: MetadataConfig = Field(default_factory=MetadataConfig)
    content: ContentConfig = Field(default_factory=ContentConfig)
    theme: ThemeConfig = Field(default_factory=ThemeConfig)
    background: BackgroundConfig = Field(default_factory=BackgroundConfig)
    layout: LayoutConfig = Field(default_factory=LayoutConfig)
    logo: LogoConfig = Field(default_factory=LogoConfig)
    chips: list[ChipConfig] = Field(default_factory=list, max_length=8)
    patterns: PatternsConfig = Field(default_factory=PatternsConfig)
    effects: EffectsConfig = Field(default_factory=EffectsConfig)
    right_widget: RightWidgetConfig = Field(default_factory=RightWidgetConfig)


class Preset(StudioModel):
    id: str
    name: str
    tags: list[str]
    config: BannerConfig


class RenderRequest(StudioModel):
    config: BannerConfig


class SvgAnalyzeRequest(StudioModel):
    svg: str = Field(min_length=1, max_length=80_000)


class SvgAnalyzeResponse(StudioModel):
    width: int | None
    height: int | None
    title: str | None
    description: str | None
    colors: list[str]
    text: list[str]
