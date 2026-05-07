# AI-Powered Data Intelligence Platform

Enterprise-grade AI-native full-stack platform with FastAPI + React, hybrid NL→SQL and RAG orchestration.

## Architecture
- API Gateway: FastAPI (`backend/main.py`)
- Structured pipeline: upload CSV/XLSX → pandas → SQL tables → NL→SQL engine
- Document pipeline: upload PDF/TXT → chunk → embeddings → FAISS retrieval
- Orchestrator: query classifier + router + aggregator for SQL/RAG/Hybrid responses

## Setup
### Backend
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## API (v1)
- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `POST /api/v1/upload/structured`
- `POST /api/v1/upload/document`
- `POST /api/v1/query`

## Folder Structure
- `backend/api`, `backend/auth`, `backend/sql_engine`, `backend/rag`, `backend/orchestrator`, `backend/analytics`
- `frontend/src/pages`, `components`, `routes`, `context`, `services`

## Deployment
- Backend: Render (`render.yaml`)
- Frontend: Vercel (`frontend/vercel.json`)
- Docker: `Dockerfile`

## Screenshots
- [ ] Dashboard
- [ ] Query Workspace
- [ ] Upload Center

## Future Scope
- External DB connectors (MySQL/Postgres/Snowflake)
- RBAC and multi-tenant workspaces
- Collaborative annotation and saved analysis
- Agentic workflows and memory
- Exportable dashboards and scheduled insights
