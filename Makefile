SHELL := /bin/sh

APP_NAME := git-banner-svg-studio
BACKEND_PORT ?= 8001
FRONTEND_PORT ?= 5173

.PHONY: help install dev dev-backend dev-frontend test test-backend test-frontend lint typecheck build docker-build docker-up docker-down docker-logs clean

help:
	@printf "%s\n" \
		"Targets:" \
		"  make install        Install npm and uv dependencies" \
		"  make dev            Run backend and frontend dev servers" \
		"  make test           Run backend and frontend tests" \
		"  make lint           Run Python lint and type checks" \
		"  make build          Build the frontend" \
		"  make docker-build   Build the production Docker image" \
		"  make docker-up      Start the app with Docker Compose" \
		"  make docker-down    Stop Docker Compose services"

install:
	npm install
	uv sync --all-groups

dev:
	$(MAKE) -j2 dev-backend dev-frontend

dev-backend:
	uv run uvicorn banner_studio.main:app --app-dir backend --host 0.0.0.0 --port $(BACKEND_PORT) --reload

dev-frontend:
	VITE_API_BASE=http://127.0.0.1:$(BACKEND_PORT) npm run dev:frontend -- --port $(FRONTEND_PORT)

test: typecheck test-frontend test-backend

test-backend:
	uv run pytest

test-frontend:
	npm run test

lint:
	uv run ruff check
	uv run ty check backend

typecheck:
	npm run typecheck

build:
	npm run build

docker-build:
	docker compose build

docker-up:
	docker compose up --build

docker-down:
	docker compose down

docker-logs:
	docker compose logs -f banner-studio

clean:
	rm -rf dist coverage .pytest_cache .ruff_cache .ty
