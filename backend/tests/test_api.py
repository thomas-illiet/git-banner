from __future__ import annotations

from typing import get_args
from xml.etree import ElementTree

from banner_studio.main import app
from banner_studio.models import BackgroundStyle, BannerConfig, ChipConfig, WidgetKind
from banner_studio.presets import PRESETS
from banner_studio.renderer import (
    chip_dot_center_x,
    chip_dot_radius,
    chip_side_padding,
    chip_text_x,
    chip_width,
    estimated_text_width,
    render_banner_svg,
)
from banner_studio.widget_renderer import render_widget
from banner_studio.widgets.registry import WIDGET_RENDERERS
from fastapi.testclient import TestClient

client = TestClient(app)


def test_health_reports_svg_only() -> None:
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "format": "svg"}


def test_presets_are_generatable_svg_configs() -> None:
    response = client.get("/api/presets")

    assert response.status_code == 200
    presets = response.json()
    assert len(presets) == 100
    assert len({preset["id"] for preset in presets}) == 100
    assert "previewPng" not in presets[0]

    for preset in presets:
        svg_response = client.post("/api/render/svg", json={"config": preset["config"]})
        assert svg_response.status_code == 200
        svg = svg_response.text
        ElementTree.fromstring(svg)
        assert svg.startswith("<svg")
        assert 'role="img"' in svg
        assert 'width="1280"' in svg
        assert 'height="360"' in svg
        assert "<title" in svg
        assert preset["config"]["content"]["title"] in svg


def test_render_escapes_text_content() -> None:
    preset = PRESETS[0].config.model_copy(deep=True)
    preset.content.title = "<script>alert(1)</script>"
    preset.metadata.title = "Escaping test"

    response = client.post("/api/render/svg", json={"config": preset.model_dump(by_alias=True)})

    assert response.status_code == 200
    assert "<script>" not in response.text
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in response.text


def test_eyebrow_keeps_clear_space_above_title() -> None:
    preset = next(item for item in PRESETS if item.id == "go-service")
    svg = render_banner_svg(preset.config)
    root = ElementTree.fromstring(svg)
    text_nodes = {
        ("".join(node.itertext())): node for node in root.iter() if node.tag.endswith("text")
    }
    eyebrow = text_nodes["GO / SERVICE"]
    title = text_nodes["Go service"]
    title_y = float(title.attrib["y"])
    eyebrow_y = float(eyebrow.attrib["y"])
    title_size = float(title.attrib["font-size"])

    assert title_y - eyebrow_y >= title_size * 0.82


def test_all_widget_kinds_render_valid_svg() -> None:
    widget_kinds = list(get_args(WidgetKind))

    for widget_kind in widget_kinds:
        config = BannerConfig()
        config.right_widget.kind = widget_kind
        config.right_widget.lines = ["lint", "test", "ship"]
        ElementTree.fromstring(render_banner_svg(config))


def test_all_rendered_widget_kinds_are_registered() -> None:
    widget_kinds = set(get_args(WidgetKind)) - {"none"}

    assert set(WIDGET_RENDERERS) == widget_kinds
    assert all(callable(renderer) for renderer in WIDGET_RENDERERS.values())


def test_widget_bodies_keep_clear_bottom_padding() -> None:
    widget_kinds = [kind for kind in get_args(WidgetKind) if kind != "none"]

    for widget_kind in widget_kinds:
        config = BannerConfig()
        config.right_widget.kind = widget_kind
        widget_x = 900
        widget_y = max(54, min(config.canvas.height - config.layout.widget_height - 48, 96))
        widget_bottom = widget_y + config.layout.widget_height
        svg = f'<svg xmlns="http://www.w3.org/2000/svg">{render_widget(config, widget_x)}</svg>'
        root = ElementTree.fromstring(svg)
        max_body_y = max_widget_body_y(root, widget_x, widget_y)

        assert widget_bottom - max_body_y >= 16, widget_kind


def test_all_background_styles_render_valid_svg() -> None:
    background_styles = list(get_args(BackgroundStyle))

    for background_style in background_styles:
        config = BannerConfig()
        config.background.style = background_style
        svg = render_banner_svg(config)
        ElementTree.fromstring(svg)
        assert "<svg" in svg


def test_chip_renderer_keeps_padding_for_edited_labels() -> None:
    config = BannerConfig()
    config.chips = [
        ChipConfig(label="testdddd", color="#FACC15"),
        ChipConfig(label="Search", color="#38BDF8"),
        ChipConfig(label="Docs", color="#22C55E"),
    ]

    svg = render_banner_svg(config)
    expected_width = (
        chip_text_x(config.layout.chip_size)
        + estimated_text_width(config.chips[0].label, config.layout.chip_size)
        + chip_side_padding(config.layout.chip_size)
    )

    assert chip_width(config.chips[0], config.layout.chip_size) == expected_width
    assert 'dominant-baseline="middle"' in svg
    ElementTree.fromstring(svg)


def test_chip_renderer_balances_dot_text_and_end_padding() -> None:
    size = 17
    chip = ChipConfig(label="Orders", color="#38BDF8")
    left_padding = chip_dot_center_x(size) - chip_dot_radius(size)
    gap_after_dot = chip_text_x(size) - (chip_dot_center_x(size) + chip_dot_radius(size))
    right_padding = (
        chip_width(chip, size) - chip_text_x(size) - estimated_text_width(chip.label, size)
    )

    assert left_padding == chip_side_padding(size)
    assert gap_after_dot == chip_side_padding(size)
    assert right_padding == chip_side_padding(size)


def test_zip_export_endpoint_is_removed() -> None:
    response = client.post("/api/export/zip", json={"items": []})

    assert response.status_code in {404, 405}
    assert response.headers.get("content-type") != "application/zip"


def test_analyze_rejects_dangerous_svg() -> None:
    response = client.post(
        "/api/analyze/svg",
        json={"svg": '<svg width="10" height="10"><script>alert(1)</script></svg>'},
    )

    assert response.status_code == 400


def test_analyze_extracts_svg_metadata() -> None:
    response = client.post(
        "/api/analyze/svg",
        json={
            "svg": (
                '<svg width="1280" height="360">'
                "<title>Demo</title><desc>Example</desc>"
                '<text fill="#38BDF8">Hello</text></svg>'
            ),
        },
    )

    assert response.status_code == 200
    assert response.json()["width"] == 1280
    assert response.json()["height"] == 360
    assert response.json()["title"] == "Demo"
    assert response.json()["colors"] == ["#38BDF8"]


def max_widget_body_y(root: ElementTree.Element, widget_x: int, widget_y: int) -> float:
    """Approximate simple widget shape bounds while ignoring the card shell."""
    max_y = 0.0
    for element in root.iter():
        tag = element.tag.rsplit("}", maxsplit=1)[-1]
        if tag == "rect":
            x = float(element.attrib.get("x", "0"))
            y = float(element.attrib.get("y", "0"))
            height = float(element.attrib.get("height", "0"))
            if x == widget_x and y == widget_y:
                continue
            max_y = max(max_y, y + height)
        elif tag == "circle":
            max_y = max(
                max_y,
                float(element.attrib.get("cy", "0")) + float(element.attrib.get("r", "0")),
            )
        elif tag == "ellipse":
            max_y = max(
                max_y,
                float(element.attrib.get("cy", "0")) + float(element.attrib.get("ry", "0")),
            )
        elif tag == "text":
            max_y = max(max_y, float(element.attrib.get("y", "0")))
    return max_y
