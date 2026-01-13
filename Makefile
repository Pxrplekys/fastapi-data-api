up:
	docker compose up --build -d

down:
	docker compose down -v

logs:
	docker compose logs -f api

migrate:
	docker compose exec api alembic upgrade head

test:
	docker compose exec api pytest -q
