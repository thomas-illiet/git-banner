<p align="center">
  <img src="assets/readme-banner.svg" alt="Git Banner SVG Studio banner" width="100%">
</p>

# Git Banner SVG Studio

Design, preview, and export polished project banners as pure SVG. The studio combines a fast Vue 3 editor with a FastAPI renderer so README headers stay crisp, portable, and easy to version.

## Highlights

- Live SVG preview with responsive fit and 1:1 modes.
- 100 ready-to-edit presets for developer, infrastructure, CI/CD, and product banners.
- Rich controls for text, layout, palettes, logos, background patterns, and right-side widgets.
- SVG and JSON export for the current banner.
- Safe SVG logo import with backend sanitization and analysis helpers.
- Docker-ready production build served by FastAPI.

## Documentation

| Guide | What it covers |
| --- | --- |
| [Docs index](docs/README.md) | Map of the project documentation |
| [Architecture](docs/architecture.md) | Frontend, backend, rendering flow, and key boundaries |
| [Configuration](docs/configuration.md) | Environment variables, ports, banner config, and limits |
| [Deployment](docs/deployment.md) | Docker, production runtime, health checks, and hosting notes |
| [Development](docs/development.md) | Local setup, commands, testing, and contribution workflow |
| [API](docs/api.md) | HTTP endpoints, payloads, and example requests |
| [Troubleshooting](docs/troubleshooting.md) | Common setup, rendering, and Docker issues |

## Stack

- Frontend: Vue 3, Vuetify, Vite, TypeScript, Lucide icons.
- Backend: FastAPI, Pydantic, Python, pure SVG rendering.
- Tooling: Vitest, vue-tsc, pytest, ruff, uv, Docker Compose.

## Quick Start

```bash
npm install
uv sync --all-groups
make dev
```

Open the app at <http://localhost:5173>. The API runs at <http://localhost:8001/api/health>.

You can also run the two dev servers separately:

```bash
npm run dev:backend
VITE_API_BASE=http://127.0.0.1:8001 npm run dev:frontend
```

## Docker

```bash
make docker-up
```

The production app is served from <http://localhost:8001>.

## Useful Commands

```bash
make install      # Install npm and uv dependencies
make dev          # Run frontend and backend dev servers
make test         # Run typecheck, frontend tests, and backend tests
make lint         # Run Python lint and type checks
make build        # Build the frontend
make docker-down  # Stop Docker Compose services
```

## API

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/api/health` | Health check |
| `GET` | `/api/presets` | List editable banner presets |
| `POST` | `/api/render/svg` | Render a banner config to SVG |
| `POST` | `/api/export/svg` | Download the current banner SVG |
| `POST` | `/api/analyze/svg` | Inspect uploaded SVG metadata safely |

## Verification

```bash
npm run typecheck
npm test
npm run build
uv run pytest
uv run ruff check
uv run ty check
```

## Project Layout

```text
backend/              FastAPI app, models, presets, SVG renderer
frontend/src/         Vue studio UI and composables
assets/               README and repository visuals
dist/                 Production frontend build output
```
