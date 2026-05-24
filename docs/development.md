# Development

This guide covers local setup, common commands, and the expected change workflow.

## Requirements

- Node.js and npm for the Vue/Vite frontend.
- Python `>=3.13`.
- `uv` for Python dependency management.
- Docker and Docker Compose for production-style runs.

## Install Dependencies

```bash
make install
```

Equivalent manual commands:

```bash
npm install
uv sync --all-groups
```

## Run Locally

Start frontend and backend together:

```bash
make dev
```

Default URLs:

```text
Frontend: http://localhost:5173
Backend:  http://localhost:8001/api/health
```

Run servers separately:

```bash
npm run dev:backend
VITE_API_BASE=http://127.0.0.1:8001 npm run dev:frontend
```

The Makefile dev frontend target sets `VITE_API_BASE` so the Vite app talks to the FastAPI backend.

## Checks

Run the common verification suite:

```bash
make test
```

Individual checks:

```bash
npm run typecheck
npm test
npm run build
uv run pytest
uv run ruff check
uv run ty check backend
```

## Frontend Workflow

Frontend code lives in `frontend/src`.

Use these patterns:

- Keep feature UI in focused Vue SFCs.
- Keep state derivations in `computed`.
- Keep API calls in `api/` or composables.
- Keep downloads in `useExport`.
- Keep config shape aligned with backend models.

When adding a new editor control:

1. Add or update the TypeScript config type in `frontend/src/types/banner.ts`.
2. Add the control in `EditorPanel.vue` or a focused child component.
3. Update preview/render behavior if the value affects SVG output.
4. Add a targeted test if the behavior is easy to regress.

## Backend Workflow

Backend code lives in `backend/banner_studio`.

Use these patterns:

- Keep validation in `models.py`.
- Keep route behavior in `main.py`.
- Keep SVG rendering in `renderer.py`.
- Keep SVG safety checks in `sanitizer.py`.
- Keep preset data in `presets.py`.

When adding a new render feature:

1. Add the config field to `models.py`.
2. Mirror the field in `frontend/src/types/banner.ts`.
3. Add UI controls.
4. Render the field in `renderer.py`.
5. Add or update backend tests.

## Adding a Widget

Widget kinds exist in both frontend and backend.

Checklist:

1. Add the value to `WidgetKind` in `backend/banner_studio/models.py`.
2. Add the option to `WIDGET_OPTIONS` in `frontend/src/types/banner.ts`.
3. Add a renderer branch in `render_widget()` in `backend/banner_studio/renderer.py`.
4. Make sure `test_all_widget_kinds_render_valid_svg` still passes.

## Documentation Changes

When behavior changes, update the matching doc:

- Runtime or Docker changes: `docs/deployment.md`.
- Config shape or limits: `docs/configuration.md`.
- Module boundaries or data flow: `docs/architecture.md`.
- Commands or setup: `docs/development.md`.
- Routes or payloads: `docs/api.md`.
