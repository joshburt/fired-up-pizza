# ──────────────────────────────────────────────────────────────────────────────
# python.mk — Virtual environment, install, format, lint, typecheck, security
# ──────────────────────────────────────────────────────────────────────────────

# ── Venv bootstrap ────────────────────────────────────────────────────────────
$(VENV_DIR)/activate: pyproject.toml uv.lock
	@test -d $(VENV_DIR) || uv venv $(VENV_DIR)
	uv sync --all-extras
	@touch $(VENV_DIR)/activate

.PHONY: install
install: $(VENV_DIR)/activate ## Install all dependencies (uv sync --all-extras)

.PHONY: format
format: $(VENV_DIR)/activate ## Format code with black + isort
	uv run black src/ tests/
	uv run isort src/ tests/

.PHONY: lint
lint: $(VENV_DIR)/activate ## Lint with ruff + black --check + isort --check
	uv run ruff check src/ tests/
	uv run black --check src/ tests/
	uv run isort --check src/ tests/

.PHONY: typecheck
typecheck: $(VENV_DIR)/activate ## Type-check with mypy (strict)
	uv run mypy src/

.PHONY: security
security: $(VENV_DIR)/activate ## Security scan with bandit
	uv run bandit -r src/ -c pyproject.toml

.PHONY: build
build: $(VENV_DIR)/activate ## Build a wheel with uv build --wheel
	uv build --wheel

.PHONY: run
run: $(VENV_DIR)/activate ## Run uvicorn dev server with reload
	uv run uvicorn fired_up_pizza.api.app:create_app_from_settings --reload --host 0.0.0.0 --port 8000

.PHONY: clean
clean: ## Remove build, cache, and coverage artifacts
	rm -rf dist/ *.egg-info/ .coverage coverage.xml htmlcov/ .pytest_cache/ .mypy_cache/ .ruff_cache/ __pycache__/
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name '*.pyc' -delete