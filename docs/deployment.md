# Deployment

The production app is a FastAPI server that also serves the built Vue frontend. Docker Compose is the recommended deployment path for this project.

## Build and Run with Docker Compose

```bash
make docker-up
```

This runs:

```bash
docker compose up --build
```

The app is available at:

```text
http://localhost:8001
```

The API health endpoint is:

```text
http://localhost:8001/api/health
```

## Container Shape

The Dockerfile has two stages:

1. `frontend-builder`
   - Installs Node.js and npm.
   - Runs `npm ci`.
   - Builds the Vite frontend with `npm run build`.
2. `runtime`
   - Installs Python dependencies with `uv sync --frozen --no-dev`.
   - Copies the backend and built `dist`.
   - Drops to the non-root `appuser`.
   - Runs Uvicorn from the project virtual environment on `0.0.0.0:8001`.

## Runtime Environment

The container sets:

```bash
BANNER_STUDIO_STATIC_DIR=/app/dist
BANNER_STUDIO_CORS_ORIGINS=http://localhost:8001,http://127.0.0.1:8001
```

FastAPI uses this directory to serve `index.html` and static assets. Unknown non-API paths fall back to the SPA entrypoint.

For a split frontend/API deployment, set `BANNER_STUDIO_CORS_ORIGINS` to the public frontend origin list, separated by commas.

## Health Check

Docker Compose defines a health check against:

```text
http://127.0.0.1:8001/api/health
```

Expected response:

```json
{
  "status": "ok",
  "format": "svg"
}
```

## Changing the Public Port

Edit `docker-compose.yml`:

```yaml
ports:
  - "9000:8001"
```

The app would then be available at `http://localhost:9000` while Uvicorn still listens on `8001` inside the container.

## Reverse Proxy Notes

When placing the app behind Nginx, Caddy, Traefik, or another reverse proxy:

- Proxy all `/api/*` routes to the FastAPI container.
- Proxy all other routes to the same FastAPI container, since it serves the SPA.
- Preserve standard headers such as `Host`, `X-Forwarded-For`, and `X-Forwarded-Proto`.
- Increase request body limits if users need to analyze larger SVG files.

## Production Checklist

- Run `npm run build` locally before shipping major frontend changes.
- Run `uv run pytest` for backend route and renderer coverage.
- Confirm `/api/health` returns `200`.
- Confirm `/api/render/svg` returns `image/svg+xml`.
- Confirm the SPA loads through the deployed public URL.
- Keep generated SVG output cacheable only when the config is stable or content-addressed.
- Run the container as a non-root user and keep CORS origins explicit for split deployments.
