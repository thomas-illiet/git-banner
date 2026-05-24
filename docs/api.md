# API

The backend is a FastAPI service. In development it usually runs at `http://localhost:8001`. In Docker, the same port is exposed by default.

## Health

```http
GET /api/health
```

Response:

```json
{
  "status": "ok",
  "format": "svg"
}
```

## Presets

```http
GET /api/presets
```

Returns the editable preset list.

Each preset contains:

- `id`: stable preset identifier.
- `name`: display name.
- `tags`: searchable tags.
- `config`: full `BannerConfig`.

Example:

```bash
curl http://localhost:8001/api/presets
```

## Render SVG

```http
POST /api/render/svg
Content-Type: application/json
```

Payload:

```json
{
  "config": {
    "canvas": {
      "width": 1280,
      "height": 360,
      "radius": 28,
      "safeMargin": 84
    },
    "metadata": {
      "title": "Git Banner",
      "description": "Generated README banner."
    },
    "content": {
      "eyebrow": "",
      "title": "Git Banner",
      "subtitle": "Generated SVG banner",
      "alignment": "left"
    },
    "theme": {
      "backgroundFrom": "#111827",
      "backgroundMid": "#1F2937",
      "backgroundTo": "#0F172A",
      "accentPrimary": "#E11D48",
      "accentSecondary": "#F59E0B",
      "accentTertiary": "#38BDF8",
      "text": "#F9FAFB",
      "muted": "#CBD5E1",
      "panel": "#0B1120",
      "panelText": "#E5E7EB",
      "stroke": "#475569"
    },
    "background": {
      "style": "wave",
      "waveOpacity": 0.16,
      "gridOpacity": 0.16,
      "density": 5
    },
    "layout": {
      "logoX": 94,
      "logoY": 86,
      "logoSize": 146,
      "contentX": 284,
      "titleY": 150,
      "subtitleY": 203,
      "chipY": 244,
      "titleSize": 72,
      "subtitleSize": 22,
      "chipSize": 17,
      "widgetWidth": 210,
      "widgetHeight": 174
    },
    "logo": {
      "kind": "glyph",
      "label": "GH",
      "glyph": "package",
      "background": "#F9FAFB",
      "foreground": "#111827",
      "customSvg": null
    },
    "chips": [
      {
        "label": "SVG",
        "color": "#38BDF8"
      }
    ],
    "patterns": {
      "grid": true,
      "wave": true,
      "dots": false,
      "circuit": false,
      "rings": false,
      "scanlines": false
    },
    "effects": {
      "shadow": true,
      "glow": false,
      "glass": false,
      "noise": false
    },
    "rightWidget": {
      "kind": "code",
      "title": "preview",
      "lines": ["build:", "svg", "export"]
    }
  }
}
```

Response:

```text
Content-Type: image/svg+xml; charset=utf-8
```

Example:

```bash
curl -X POST http://localhost:8001/api/render/svg \
  -H "Content-Type: application/json" \
  --data @banner-config.json \
  > banner.svg
```

## Export SVG

```http
POST /api/export/svg
Content-Type: application/json
```

Uses the same payload shape as `/api/render/svg`, but adds a `Content-Disposition` attachment filename based on the banner title.

## Analyze SVG

```http
POST /api/analyze/svg
Content-Type: application/json
```

Payload:

```json
{
  "svg": "<svg width=\"1280\" height=\"360\"><title>Demo</title></svg>"
}
```

Response:

```json
{
  "width": 1280,
  "height": 360,
  "title": "Demo",
  "description": null,
  "colors": [],
  "text": []
}
```

Unsafe SVG content such as scripts, event handlers, `foreignObject`, JavaScript URLs, or HTML data URLs is rejected.

## Error Behavior

- Invalid config payloads return FastAPI validation errors.
- Unsafe SVG analysis payloads return `400`.
- Unknown `/api/*` routes return `404`.

