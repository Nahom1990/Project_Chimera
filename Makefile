.PHONY: setup test build docker-test spec-check

setup:
	@echo "Syncing dependencies with uv..."
	uv sync

test:
	@echo "Running local tests..."
	uv run pytest -v

build:
	@echo "Building production container..."
	docker build -t chimera-core:latest .

docker-test:
	@echo "Running tests inside container..."
	docker build -t chimera-core:test .
	docker run --rm chimera-core:test pytest -v

spec-check:
	@echo "Verifying Core Specifications..."
	@python -c "import os, sys; \
	specs = ['.specify/specs/_meta.md', '.specify/specs/functional.md', '.specify/specs/technical.md', '.specify/specs/openclaw_integration.md']; \
	missing = [f for f in specs if not os.path.exists(f)]; \
	sys.exit(f'Missing specs: {missing}' if missing else print('All core specs present.'));"
	@echo "Verifying Lockfile..."
	@if exist uv.lock (echo uv.lock is present) else (echo uv.lock missing && exit 1)
