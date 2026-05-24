# Configuration

This project has two layers of configuration: runtime environment settings for the app itself, and banner configuration values edited by users.

## Environment Variables

| Name | Used by | Default | Purpose |
| --- | --- | --- | --- |
| `VITE_API_BASE` | Frontend | empty string | API origin used by the Vite frontend. In dev, `make dev-frontend` sets it to the backend URL. |
| `BANNER_STUDIO_STATIC_DIR` | Backend | `dist` at the repo root | Directory served by FastAPI for the production frontend bundle. |
| `BANNER_STUDIO_CORS_ORIGINS` | Backend | local Vite origins on ports `5173` and `5174` | Comma-separated list of browser origins allowed to call the API directly. |

## Make Variables

The Makefile exposes port overrides:

| Name | Default | Purpose |
| --- | --- | --- |
| `BACKEND_PORT` | `8001` | FastAPI dev server port |
| `FRONTEND_PORT` | `5173` | Vite dev server port |

Example:

```bash
BACKEND_PORT=8010 FRONTEND_PORT=5180 make dev
```

When changing the backend port for dev, make sure `VITE_API_BASE` points at the same backend origin.

## Docker Runtime

Docker Compose exposes the app on port `8001`:

```yaml
ports:
  - "8001:8001"
```

Inside the container, the backend serves the built frontend from `/app/dist` through `BANNER_STUDIO_STATIC_DIR`.

`BANNER_STUDIO_CORS_ORIGINS` is only needed for cross-origin deployments, for example when a separately hosted frontend calls the API. Same-origin Docker deployments do not rely on CORS.

## Banner Config Shape

The editable banner config is represented by:

- `backend/banner_studio/models.py` for runtime validation.
- `frontend/src/types/banner.ts` for TypeScript UI state.

High-level sections:

- `canvas`: width, height, radius, safe margin.
- `metadata`: SVG title and description.
- `content`: eyebrow, title, subtitle, alignment.
- `theme`: background, text, panel, stroke, and accent colors.
- `background`: style, density, wave opacity, grid opacity.
- `layout`: positions and font sizes.
- `logo`: glyph, Jenkins mark, monogram, or custom SVG.
- `chips`: small labeled pills under the main text.
- `patterns`: optional SVG background details.
- `effects`: shadow, glow, glass, and noise toggles.
- `rightWidget`: right-side visual widget content.

## Validation Limits

Important backend limits:

| Field | Limit |
| --- | --- |
| Canvas width | `640` to `2560` |
| Canvas height | `180` to `720` |
| Canvas radius | `0` to `80` |
| Safe margin | `24` to `180` |
| Title | `1` to `64` characters |
| Subtitle | up to `120` characters |
| Logo label | up to `8` characters |
| Custom logo SVG | up to `12000` characters |
| Chips | up to `8` items |
| Chip label | `1` to `26` characters |
| Widget lines | up to `5` lines |
| Uploaded SVG analysis payload | up to `80000` characters |

Colors must be hex values matching `#RGB`, `#RRGGBB`, or compatible 3-8 digit hex forms.

## Updating Defaults

To change default app values, update both sides when applicable:

1. Backend defaults in `backend/banner_studio/models.py`.
2. Frontend defaults in `frontend/src/types/banner.ts`.
3. Preset definitions in `backend/banner_studio/presets.py` if presets should also change.
4. Tests for any behavior or validation changes.
