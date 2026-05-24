# Architecture

Git Banner SVG Studio is a split Vue/FastAPI app. The frontend owns the editing experience and sends typed banner configs to the backend, while the backend validates the config and returns pure SVG.

## System Overview

```text
Browser
  |
  | Vue 3 + Vuetify editor
  | - preset gallery
  | - live preview
  | - right editor panel
  | - SVG / JSON export controls
  v
FastAPI backend
  |
  | Pydantic config validation
  | SVG sanitization / analysis
  | Pure string-based SVG renderer
  v
SVG output
```

## Frontend

The frontend lives in `frontend/src`.

Key areas:

- `components/banner/BannerWorkbench.vue` is the main composition shell.
- `components/banner/WorkbenchAppBar.vue` and `WorkbenchMobileTopbar.vue` own the workbench navigation actions.
- `components/banner/PresetGallery.vue` displays and filters presets.
- `components/banner/BannerPreview.vue` renders the current SVG in the browser.
- `components/banner/EditorPanel.vue` is now the slim right-side editor shell.
- `components/banner/EditorHero.vue`, `EditorRail.vue`, and `EditorCommandBar.vue` own the fixed editor chrome.
- `components/banner/EditorContentSection.vue`, `EditorLayoutSection.vue`, `EditorColorsSection.vue`, `EditorLogoSection.vue`, `EditorPatternsSection.vue`, `EditorWidgetSection.vue`, and `EditorExportSection.vue` own one editor tab each.
- `components/banner/ExportPanel.vue` handles SVG and JSON export/import actions.
- `composables/usePreviewRender.ts` coordinates render calls and fallback rendering.
- `composables/usePresetPreviews.ts` preloads preset thumbnail SVGs with bounded concurrency.
- `composables/useExport.ts` downloads SVG and JSON files.
- `types/banner.ts` mirrors the backend banner config shape in TypeScript.

The UI follows a simple data flow:

```text
Preset or imported JSON
  -> currentConfig
  -> EditorPanel mutates the active config through v-model
  -> usePreviewRender sends config to /api/render/svg
  -> BannerPreview displays returned SVG
```

## Backend

The backend lives in `backend/banner_studio`.

Key modules:

- `main.py` defines FastAPI routes and static frontend serving.
- `models.py` defines Pydantic models and validation limits.
- `presets.py` builds the preset library.
- `renderer.py` converts `BannerConfig` into SVG.
- `widgets/` contains one renderer module per right-side widget, registered through `widgets/registry.py`.
- `sanitizer.py` validates uploaded SVG content before analysis or logo use.

The backend rejects unknown fields through the shared `StudioModel` config. This keeps imported JSON and API payloads strict, which is useful because configs are later rendered into SVG.

## Rendering Pipeline

1. A user changes a field in the editor.
2. The frontend debounces render updates briefly.
3. The frontend posts `{ "config": ... }` to `/api/render/svg`.
4. FastAPI validates the config with Pydantic.
5. `renderer.py` generates the SVG from sanitized text and controlled attributes.
6. The frontend encodes the SVG as a data URI and displays it in an `<img>`.

If the backend is unavailable, `usePreviewRender.ts` uses `fallbackRenderSvg()` from `frontend/src/utils/svg.ts`. That fallback is intentionally simpler than the backend renderer and exists to keep the UI usable during local backend failures.

## Design Boundaries

- The frontend should stay responsible for interaction, state, controls, and downloads.
- The backend should stay responsible for validation, preset source data, sanitization, and production SVG rendering.
- Shared config changes must be updated in both `backend/banner_studio/models.py` and `frontend/src/types/banner.ts`.
- New widget kinds must be added to the backend `WidgetKind`, a dedicated `widgets/<kind>.py` renderer, `widgets/registry.py`, and frontend `WIDGET_OPTIONS`.
