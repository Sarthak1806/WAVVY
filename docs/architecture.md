# WAVYY Architecture (MVP)

## Overview
WAVYY is an AI tool discovery platform designed to help users find and evaluate AI tools through category browsing, filtering, and rule-based recommendations.

## MVP Components
1. **Frontend (`apps/web`)**
   - React 18+ with TypeScript bundled by Vite.
   - Modular UI structure: discovery filters, tool cards, layout components, and recommendation views.

2. **Backend (`apps/api`)**
   - FastAPI REST API on Python 3.12.
   - Pydantic v2 schemas for request validation and response serialization.
   - SQLAlchemy 2.0 ORM with PostgreSQL backend.
   - Alembic for database migrations.

3. **Recommendation Engine (`apps/api/app/engine/recommender.py`)**
   - MVP: Rule-based recommendation engine leveraging category matching, tag overlap, pricing criteria, and popularity metrics.
   - Future Phases: Vector embeddings, semantic search via pgvector, automated scrapers, and AI enrichment agents.
