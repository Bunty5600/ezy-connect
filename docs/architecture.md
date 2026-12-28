# Architecture

The repository is split into three application areas:

- `frontend/`: React, TypeScript, Vite, Tailwind CSS, and browser-side integrations.
- `backend/`: FastAPI API surface, configuration, and SQLAlchemy database setup.
- `ai_engine/`: reserved package/configuration boundary for future agent workflows.

`infrastructure/docker-compose.yml` provides local PostgreSQL, Redis, and Qdrant
services. The API currently exposes `GET /health` and mounts an empty versioned
API router at `/api/v1`. No database connection is required to start the API.

The frontend is served by Vite during development. Its API base URL can be
configured with `VITE_API_BASE_URL`; no API calls are required by the initial
landing page.
