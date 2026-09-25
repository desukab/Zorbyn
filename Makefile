install:
	python -m pip install -e '.[dev]'
test:
	pytest -q
lint:
	ruff check .
api:
	uvicorn zorbyn.api:app --reload
db:
	docker compose up -d postgres
