# COXBIT SmartFarm AI

AI-powered integrated crop detection and intelligent smart farming platform.

## Project status
Initial repository scaffold and starter files. This is a development prototype, not a production application. AI models, authentication, database persistence, live weather and expert workflows are not yet connected.

## Technology direction
- Frontend: HTML, CSS and vanilla JavaScript
- Backend: Python and FastAPI
- AI research: PyTorch / OpenCV
- Database: PostgreSQL
- Mobile application: later phase

## Repository map
- frontend/ — browser application
- backend/ — API and application services
- ai/ — crop identification, disease screening, CropTriage and evaluation
- database/ — schema migrations and seed data
- research/ — datasets, protocols and evaluation reports
- docs/ — architecture, requirements and SIH documentation
- tests/ — automated tests

## Run starter frontend
Open frontend/index.html in a browser.

## Run starter API
From the repository root:
```bash
pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload
```
Health check: http://127.0.0.1:8000/health

## Principles
Build and validate tomato first; communicate uncertainty; refer uncertain or high-risk cases to a qualified agricultural expert; use consented, licensed data; protect farmer privacy; never commit secrets or private datasets.

See docs/ for the initial scope and architecture.
