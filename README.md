# FastAPI Data API (Postgres + Tests + Docker + CI)

Production-style API with:
- FastAPI + Pydantic v2
- SQLAlchemy 2.0 + Postgres
- Alembic migrations
- API Key auth (`x-api-key`)
- CRUD + filters + pagination + sorting
- Pytest + GitHub Actions CI
- Docker / docker-compose

## Architecture (simple)
Client -> FastAPI -> SQLAlchemy -> Postgres

## Run locally (Docker)
1) Copy env:
```bash
cp .env.example .env
```

2) Start:
```bash
docker compose up --build
```

API: http://localhost:8000  
Swagger: http://localhost:8000/docs

## Create DB tables (choose one)
### Option A: Quick create (no migrations)
If you just want to run right away, you can create tables from models in Python:
```bash
docker compose exec api python -c "from app.core.db import engine; from app.models.company import Base; Base.metadata.create_all(bind=engine); print('tables created')"
```

### Option B: Alembic (recommended)
Generate migration (one-time):
```bash
docker compose exec api alembic revision --autogenerate -m "create companies"
```

Apply:
```bash
docker compose exec api alembic upgrade head
```

## Auth
Add header:
- `x-api-key: dev-secret-key`

## Example calls
Create:
```bash
curl -X POST http://localhost:8000/companies \
  -H "Content-Type: application/json" \
  -H "x-api-key: dev-secret-key" \
  -d '{"name":"Acme","sector":"AI","country":"FR","employees":10,"is_active":true}'
```

List with filters:
```bash
curl "http://localhost:8000/companies?country=FR&limit=20&offset=0&sort=-id" \
  -H "x-api-key: dev-secret-key"
```

## Tests (local)
```bash
pytest -q
```
