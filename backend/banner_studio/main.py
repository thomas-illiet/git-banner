from __future__ import annotations

from os import environ
from pathlib import Path
from re import sub

from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse

from banner_studio.models import (
    BannerConfig,
    Preset,
    RenderRequest,
    SvgAnalyzeRequest,
    SvgAnalyzeResponse,
)
from banner_studio.presets import PRESETS
from banner_studio.renderer import render_banner_svg
from banner_studio.sanitizer import analyze_svg

DEFAULT_STATIC_DIR = Path(__file__).resolve().parents[2] / "dist"
STATIC_DIR = Path(environ.get("BANNER_STUDIO_STATIC_DIR", str(DEFAULT_STATIC_DIR))).resolve()
DEFAULT_CORS_ORIGINS = (
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:5174",
    "http://127.0.0.1:5174",
)


def configured_cors_origins() -> list[str]:
    """Read allowed browser origins from the environment, falling back to local dev ports."""
    raw_origins = environ.get("BANNER_STUDIO_CORS_ORIGINS")
    if not raw_origins:
        return list(DEFAULT_CORS_ORIGINS)
    return [origin.strip() for origin in raw_origins.split(",") if origin.strip()]


app = FastAPI(title="Git Banner SVG Studio", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=configured_cors_origins(),
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health() -> dict[str, str]:
    """Return a lightweight health payload for local and container checks."""
    return {"status": "ok", "format": "svg"}


@app.get("/api/presets", response_model=list[Preset])
def list_presets() -> list[Preset]:
    """Return every bundled preset available to the studio UI."""
    return PRESETS


@app.post("/api/render/svg")
def render_svg(request: RenderRequest) -> Response:
    """Render a preview SVG response without download headers."""
    return svg_response(render_banner_svg(request.config))


@app.post("/api/export/svg")
def export_svg(request: RenderRequest) -> Response:
    """Render an SVG attachment with a safe filename."""
    filename = slugify(request.config.metadata.title or request.config.content.title)
    response = svg_response(render_banner_svg(request.config))
    response.headers["Content-Disposition"] = f'attachment; filename="{filename}.svg"'
    return response


@app.post("/api/analyze/svg", response_model=SvgAnalyzeResponse)
def analyze_uploaded_svg(request: SvgAnalyzeRequest) -> SvgAnalyzeResponse:
    """Validate and summarize an uploaded SVG for asset import."""
    try:
        return analyze_svg(request.svg)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/", include_in_schema=False)
def serve_index() -> Response:
    """Serve the built SPA index when available, otherwise expose API status."""
    index_path = STATIC_DIR / "index.html"
    if index_path.is_file():
        return FileResponse(index_path)
    return JSONResponse({"app": "Git Banner SVG Studio", "api": "/api/health"})


@app.get("/{full_path:path}", include_in_schema=False)
def serve_spa(full_path: str) -> Response:
    """Serve built frontend assets and fall back to the SPA index for routes."""
    if full_path.startswith("api/"):
        raise HTTPException(status_code=404, detail="Not found")

    index_path = STATIC_DIR / "index.html"
    if not index_path.is_file():
        raise HTTPException(status_code=404, detail="Frontend build not found")

    target_path = (STATIC_DIR / full_path).resolve()
    if target_path.is_file() and target_path.is_relative_to(STATIC_DIR):
        return FileResponse(target_path)
    return FileResponse(index_path)


def svg_response(svg: str) -> Response:
    """Wrap rendered SVG text in the correct image response media type."""
    return Response(content=svg, media_type="image/svg+xml; charset=utf-8")


def slugify(value: str) -> str:
    """Convert arbitrary banner titles into filesystem-friendly download names."""
    slug = sub(r"[^a-zA-Z0-9]+", "-", value.strip().lower()).strip("-")
    return slug[:64] or "git-banner"


def render_config(config: BannerConfig) -> str:
    """Compatibility helper used by tests and scripts to render a config."""
    return render_banner_svg(config)
