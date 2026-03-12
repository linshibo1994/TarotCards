# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

AI-powered tarot reading platform. Full-stack app with FastAPI backend + Vue 3 frontend. Mystical dark theme (deep purple + gold).

## Development Commands

### Backend (FastAPI, port 7100)
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 7100
```

### Frontend (Vue 3 + Vite, port 3100)
```bash
cd frontend
npm install
npm run dev          # dev server
npm run build        # production build
```

### Docker (via Makefile)
```bash
make dev             # dev environment (foreground)
make dev-d           # dev environment (background)
make prod            # production environment
make stop            # stop all services
make logs-backend    # backend logs
make logs-frontend   # frontend logs
make shell-backend   # enter backend container
make migrate         # run database migrations (alembic)
```

### API Documentation
- Swagger UI: http://localhost:7100/docs
- ReDoc: http://localhost:7100/redoc

## Architecture

### Backend (`backend/app/`)
Three-layer async architecture: API -> Services -> Database

- `main.py` - FastAPI entry point (port 7100)
- `config.py` - Settings from `.config` file (pydantic-settings), supports `OPENAI_*` alias for backward compat
- `api/` - Route handlers: `cards.py`, `spreads.py`, `readings.py`
- `services/` - Business logic: `card_service.py`, `spread_service.py`, `reading_service.py`, `ai_service.py`
- `models/` - SQLAlchemy 2.0 async models: `card.py` (78 cards), `spread.py`, `reading.py`
- `schemas/` - Pydantic validation; `response.py` defines unified API response format
- `db/database.py` - Async session management (SQLite dev / PostgreSQL prod)
- `db/init_data.py` - Seeds 78 tarot cards + 2 spreads on first run
- `utils/shuffle.py` - Fisher-Yates shuffle

AI service supports multiple providers: OpenAI, Anthropic, and custom OpenAI-compatible endpoints (configured via `AI_PROVIDER`, `AI_API_KEY`, `AI_BASE_URL` in `.config`).

### Frontend (`frontend/src/`)
Vue 3 Composition API + TypeScript + Pinia + Tailwind CSS

- `views/` - 4 pages: `Home.vue` -> `SpreadSelect.vue` -> `Reading.vue` -> `Result.vue`
- `components/tarot/` - Core components: `TarotCard.vue`, `CardDeck.vue`, `ShuffleAnimation.vue`, `DrawAnimation.vue`, `SpreadLayout.vue`, `CelticCrossLayout.vue`, `AIInterpretation.vue`, `ShareResult.vue`
- `components/common/StarBackground.vue` - Particle star field background
- `stores/reading.ts` - Reading flow state; `stores/tarot.ts` - Card data state
- `api/` - Axios client configured to proxy to backend at port 7100 (see `vite.config.ts`)
- `types/` - TypeScript type definitions for cards, spreads, readings
- Animations: GSAP for shuffle/draw, CSS 3D transforms for card flip

### Key API Endpoints
- `GET /api/v1/cards` - All 78 tarot cards
- `GET /api/v1/cards/{id}` - Single card detail
- `GET /api/v1/spreads` - Available spreads (single card, three card)
- `POST /api/v1/readings` - Create reading (draws cards + AI interpretation)
- `GET /api/v1/readings/{id}` - Get reading result

### Data Flow
User selects spread -> Shuffle animation -> Draw cards -> Flip animation -> Backend AI interpretation -> Result display -> Share (html2canvas)

## Configuration

Backend reads from `.config` file (not `.env`). See `.config.example` for template. Key settings:
- `DATABASE_URL` - Default: `sqlite+aiosqlite:///./tarotcards.db`
- `AI_PROVIDER` / `AI_MODEL` / `AI_API_KEY` / `AI_BASE_URL` - AI provider config
- `CORS_ORIGINS` - Supports comma-separated string, JSON array, or `*`

## Design System

Dark-only theme. Reference `docs/ui-style-guide.md` for full spec.
- Colors: mystical purple (#1a0a2e) background, gold (#d4af37) accents
- Fonts: Cinzel (titles), Inter (body), Marcellus (decorative)
- Icons: lucide-vue-next (no emoji, no inline SVG)
- Card flip: CSS 3D `perspective: 1000px` + `rotateY(180deg)` with 0.8s bounce easing
- Celtic Cross layout uses 3D z-axis positioning to avoid card overlap (position 2 at z:30px)

## Conventions

- All comments and documentation in Chinese (Simplified)
- Backend uses fully async patterns (async SQLAlchemy, async httpx)
- Frontend uses Vue 3 `<script setup>` with TypeScript
- Unified API response format via `schemas/response.py`
- Database auto-initializes with seed data on first startup
