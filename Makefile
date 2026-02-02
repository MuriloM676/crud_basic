.PHONY: dev up down logs test migrate

dev:
	docker compose up --build

up:
	docker compose up --build -d

down:
	docker compose down

logs:
	docker compose logs -f app

test:
	pytest

migrate:
	flask db migrate -m "auto"
