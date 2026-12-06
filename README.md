# COXBIT SmartFarm AI

AI-powered integrated crop detection and intelligent smart farming platform.

## Current development status
The repository contains the first web prototype and a starter farm-data API. The API now has database models and endpoints for farmers, farms, fields and crop observations. This remains a development prototype: authentication, role-based access, real AI inference, private image storage and live weather are not yet implemented.

## Technology
- Frontend: HTML, CSS and vanilla JavaScript
- Backend: Python and FastAPI
- ORM / database: SQLAlchemy; SQLite for local setup and PostgreSQL through `DATABASE_URL`
- AI research: PyTorch / OpenCV (model selection and validation are future tasks)
- Mobile: later phase

## Run the backend locally
From the repository root:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# Windows Command Prompt:
# .venv\\Scripts\\activate.bat

pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload
```

Open the interactive API documentation at http://127.0.0.1:8000/docs and the health check at http://127.0.0.1:8000/health.

By default, the local prototype creates a SQLite database file named `smartfarm_dev.db` in the directory from which Uvicorn is launched. To use PostgreSQL, set the `DATABASE_URL` environment variable to a SQLAlchemy URL such as `postgresql+psycopg://username:password@localhost:5432/coxbit_smartfarm`.

## Initial API endpoints
- `POST /api/v1/farmers`, `GET /api/v1/farmers`
- `POST /api/v1/farms`, `GET /api/v1/farms`
- `POST /api/v1/fields`, `GET /api/v1/fields`
- `POST /api/v1/observations`, `GET /api/v1/observations`

## Repository map
- `frontend/` — browser application
- `backend/` — API, database session, models, schemas and routes
- `ai/` — crop identification, disease screening, CropTriage and evaluation
- `database/` — database design notes and future migrations
- `research/` — datasets, protocols and evaluation reports
- `docs/` — architecture, requirements and SIH documentation
- `tests/` — automated tests

## Important safeguards
- Build and validate the tomato workflow before expanding to other crops.
- Model output must be described as screening, not a confirmed diagnosis.
- Refer uncertain or high-risk cases to a qualified agricultural expert.
- Do not use unvalidated AI output to prescribe pesticides or chemical dosages.
- Obtain consent for field and research data; protect farmer-identifying information.
- Keep credentials, private datasets and real farmer images out of Git.
- The current API has no authentication. Use only synthetic test data locally.

See `docs/` and `database/README.md` for the initial design.
