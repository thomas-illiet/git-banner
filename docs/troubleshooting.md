# Troubleshooting

Use this page when the app fails to start, render, export, or build.

## Frontend Cannot Reach the Backend

Symptoms:

- Preview falls back to a simpler local SVG.
- A warning says the backend is unavailable.
- Browser network calls to `/api/render/svg` fail.

Fixes:

```bash
uv run uvicorn banner_studio.main:app --app-dir backend --host 0.0.0.0 --port 8001 --reload
```

If the backend runs on a custom port, point the frontend at it:

```bash
VITE_API_BASE=http://127.0.0.1:8010 npm run dev:frontend
```

## Port Already in Use

Use Makefile port overrides:

```bash
BACKEND_PORT=8010 FRONTEND_PORT=5180 make dev
```

For Docker, change the host-side port in `docker-compose.yml`:

```yaml
ports:
  - "9000:8001"
```

## Docker Container Is Unhealthy

Check logs:

```bash
make docker-logs
```

Check the health endpoint:

```bash
curl http://localhost:8001/api/health
```

If the frontend does not load, confirm the image was rebuilt after frontend changes:

```bash
docker compose up -d --build banner-studio
```

## SVG Import Is Rejected

The sanitizer rejects risky content, including:

- `<script>`
- `<foreignObject>`
- `javascript:`
- `data:text/html`
- inline event handlers such as `onclick=`

Remove those elements before importing the SVG as a logo or analyzing it through the API.

## Config Import Fails

Imported JSON must match `BannerConfig` exactly. Unknown fields are rejected by backend models.

Fixes:

- Export a fresh JSON config from the app and compare shapes.
- Check camelCase field names such as `safeMargin`, `backgroundFrom`, and `rightWidget`.
- Keep arrays within limits: up to `8` chips and up to `5` widget lines.

## Large Bundle Warning

`npm run build` may warn that some chunks are larger than `500 kB`. This is currently expected because Vuetify and icon assets are bundled into the app.

The build is still valid when Vite finishes with:

```text
✓ built
```

## Python Dependency Issues

Refresh the uv environment:

```bash
uv sync --all-groups
```

Then rerun:

```bash
uv run pytest
```

## Node Dependency Issues

Reinstall dependencies from the lockfile:

```bash
npm ci
```

For local development, `npm install` is also acceptable.

## Renderer Output Looks Wrong

Check these likely causes:

- Layout values place text or widgets outside the canvas.
- `contentX`, `widgetWidth`, or `safeMargin` leave too little room.
- Very long chip or widget labels are being resized to fit.
- Custom SVG logo content has an unexpected viewBox.

Use the editor's layout controls first, then inspect `backend/banner_studio/renderer.py` if the issue affects every preset.

