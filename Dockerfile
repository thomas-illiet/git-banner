FROM node:22-bookworm-slim AS frontend-builder
WORKDIR /app

COPY package.json package-lock.json tsconfig.json tsconfig.node.json vite.config.ts vitest.config.ts ./
COPY frontend ./frontend

RUN npm ci --no-audit --no-fund
RUN npm run build

FROM ghcr.io/astral-sh/uv:0.8.11-python3.13-bookworm-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_NO_CACHE=1 \
    BANNER_STUDIO_STATIC_DIR=/app/dist \
    PATH="/app/.venv/bin:${PATH}"

WORKDIR /app

COPY pyproject.toml uv.lock README.md .python-version ./
COPY backend ./backend
COPY --from=frontend-builder /app/dist ./dist

RUN uv sync --frozen --no-dev
RUN useradd --create-home --uid 10001 appuser \
    && chown -R appuser:appuser /app

USER appuser

EXPOSE 8001

CMD ["uvicorn", "banner_studio.main:app", "--app-dir", "backend", "--host", "0.0.0.0", "--port", "8001"]
