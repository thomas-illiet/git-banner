from __future__ import annotations

import re
import xml.etree.ElementTree as SafeElementTree
from dataclasses import dataclass
from html import escape

from defusedxml import ElementTree

from banner_studio.models import SvgAnalyzeResponse

TAG_RE = re.compile(r"\{.*\}(.*)")
COLOR_RE = re.compile(r"#[0-9a-fA-F]{3,8}")
DANGEROUS_RE = re.compile(
    r"(<\s*script|<\s*foreignObject|javascript:|data:text/html|on[a-z]+\s*=)",
    re.IGNORECASE,
)

ALLOWED_TAGS = {
    "svg",
    "g",
    "path",
    "rect",
    "circle",
    "ellipse",
    "line",
    "polyline",
    "polygon",
    "text",
    "defs",
    "linearGradient",
    "radialGradient",
    "stop",
}

ALLOWED_ATTRS = {
    "d",
    "x",
    "y",
    "cx",
    "cy",
    "r",
    "rx",
    "ry",
    "width",
    "height",
    "viewBox",
    "fill",
    "stroke",
    "stroke-width",
    "stroke-linecap",
    "stroke-linejoin",
    "stroke-dasharray",
    "opacity",
    "transform",
    "points",
    "font-family",
    "font-size",
    "font-weight",
    "letter-spacing",
    "text-anchor",
    "dominant-baseline",
    "stop-color",
    "offset",
    "gradientUnits",
    "x1",
    "x2",
    "y1",
    "y2",
}


@dataclass(frozen=True)
class InlineSvg:
    body: str
    view_box: tuple[float, float, float, float]


def strip_namespace(value: str) -> str:
    """Remove XML namespace wrappers from parsed SVG tag or attribute names."""
    match = TAG_RE.match(value)
    return match.group(1) if match else value


def assert_safe_svg(svg: str) -> None:
    """Reject SVG payloads with script, event handler, or unsafe URL content."""
    if DANGEROUS_RE.search(svg):
        msg = "SVG contains script, event handlers, foreignObject, or unsafe URL content."
        raise ValueError(msg)


def parse_view_box(
    value: str | None, width: str | None, height: str | None
) -> tuple[float, float, float, float]:
    """Resolve an SVG viewBox, falling back to width and height when needed."""
    if value:
        parts = [float(part) for part in value.replace(",", " ").split()]
        if len(parts) == 4:
            return (parts[0], parts[1], parts[2], parts[3])
    if width and height:
        return (0.0, 0.0, float(width), float(height))
    return (0.0, 0.0, 100.0, 100.0)


def serialize_allowed(element: SafeElementTree.Element) -> str:
    """Serialize only the supported safe subset of SVG tags and attributes."""
    tag = strip_namespace(element.tag)
    if tag not in ALLOWED_TAGS:
        return ""

    attrs: list[str] = []
    for raw_name, raw_value in element.attrib.items():
        name = strip_namespace(raw_name)
        value = str(raw_value)
        if (
            name not in ALLOWED_ATTRS
            or name.startswith("on")
            or "url(" in value
            or "javascript:" in value
        ):
            continue
        attrs.append(f'{name}="{escape(value, quote=True)}"')

    open_tag = tag if not attrs else f"{tag} {' '.join(attrs)}"
    children = "".join(serialize_allowed(child) for child in list(element))
    text = escape(element.text or "", quote=False)

    if not children and not text:
        return f"<{open_tag}/>"
    return f"<{open_tag}>{text}{children}</{tag}>"


def sanitize_inline_svg(svg: str) -> InlineSvg:
    """Return a sanitized inline SVG body plus its normalized viewBox."""
    assert_safe_svg(svg)
    root = ElementTree.fromstring(svg)
    root_tag = strip_namespace(root.tag)
    view_box = parse_view_box(
        root.attrib.get("viewBox"), root.attrib.get("width"), root.attrib.get("height")
    )

    if root_tag == "svg":
        body = "".join(serialize_allowed(child) for child in list(root))
    else:
        body = serialize_allowed(root)

    if not body:
        msg = "No supported SVG elements found."
        raise ValueError(msg)
    return InlineSvg(body=body, view_box=view_box)


def analyze_svg(svg: str) -> SvgAnalyzeResponse:
    """Extract dimensions, metadata, text, and colors from a safe SVG payload."""
    assert_safe_svg(svg)
    root = ElementTree.fromstring(svg)
    width = parse_int(root.attrib.get("width"))
    height = parse_int(root.attrib.get("height"))
    if (width is None or height is None) and root.attrib.get("viewBox"):
        view_box = parse_view_box(root.attrib.get("viewBox"), None, None)
        width = width or int(view_box[2])
        height = height or int(view_box[3])

    title = None
    description = None
    text_values: list[str] = []
    for element in root.iter():
        tag = strip_namespace(element.tag)
        value = (element.text or "").strip()
        if not value:
            continue
        if tag == "title" and title is None:
            title = value
        elif tag == "desc" and description is None:
            description = value
        elif tag == "text":
            text_values.append(value)

    colors = sorted({color.upper() for color in COLOR_RE.findall(svg)})
    return SvgAnalyzeResponse(
        width=width,
        height=height,
        title=title,
        description=description,
        colors=colors[:24],
        text=text_values[:12],
    )


def parse_int(value: str | None) -> int | None:
    """Parse a leading integer from an SVG dimension string."""
    if not value:
        return None
    match = re.match(r"^\d+", value)
    return int(match.group(0)) if match else None
