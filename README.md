# ezy-connect

**Connect Ideas. Collaborate Intelligently. Execute Faster.**

ezy-connect is an agentic AI collaboration platform concept: a shared space for
visual brainstorming, project work, discussions, decisions, knowledge, and
future AI teammates.

This repository is the first-milestone foundation. It includes a working React
frontend, a FastAPI health endpoint, environment-based configuration, SQLAlchemy
database setup, and optional local infrastructure. Authentication, product
models, collaboration features, and AI agents are not implemented yet.

## Repository layout

```text
ezy-connect/
├── frontend/       # React + TypeScript + Vite application
├── backend/        # FastAPI application and database foundation
├── ai_engine/      # AI-engine package/config boundary; no agent implementations
├── infrastructure/ # Local service definitions
└── docs/           # Initial requirements and architecture notes
```

See [docs/architecture.md](docs/architecture.md) for boundaries and
[docs/SRS.md](docs/SRS.md) for the first-milestone scope.

## Prerequisites

- Node.js 20+ and npm
- Python 3.11+
- Docker Desktop (optional; needed only to start local service containers)

## Configure environment

Copy `.env.example` to `.env` in the repository root and adjust values as
needed. `.env` is ignored by Git. The backend reads `DATABASE_URL`,
`REDIS_URL`, `QDRANT_URL`, and `OLLAMA_BASE_URL`; the frontend currently needs
no environment variables to render. The example database password is only a
local placeholder; replace it before exposing the database service.

## Frontend setup and run

In a terminal from the repository root:

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```

Open the Vite URL printed in the terminal (normally `http://localhost:5173`).
To verify a production build:

```powershell
npm.cmd run build
```

## Backend setup and run

In a second terminal from the repository root:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r backend\requirements.txt
```

Then start the API:

```powershell
$env:PYTHONPATH = "backend"
python -m uvicorn app.main:app --reload --app-dir backend
```

The API is available at `http://localhost:8000`. Check `http://localhost:8000/health`
for `{"status":"ok"}` and open `http://localhost:8000/docs` for OpenAPI docs.

## Optional local services

From the repository root, start PostgreSQL, Redis, and Qdrant with:

```powershell
docker compose -f infrastructure\docker-compose.yml up -d
```

Stop them with:

```powershell
docker compose -f infrastructure\docker-compose.yml down
```

The API process and initial frontend do not depend on these containers being
running. The database engine is configured at startup but connects lazily.

## Next milestone

Build product capabilities incrementally: data models and migrations,
authentication, shared collaboration APIs, and only then concrete AI workflows
with explicit requirements and integrations.
