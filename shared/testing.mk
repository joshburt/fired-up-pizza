# ──────────────────────────────────────────────────────────────────────────────
# testing.mk — Test targets
# ──────────────────────────────────────────────────────────────────────────────

.PHONY: test
test: $(VENV_DIR)/activate ## Run unit + integration tests with coverage
	uv run pytest tests/unit/ tests/integration/

.PHONY: test-unit
test-unit: $(VENV_DIR)/activate ## Run unit tests only
	uv run pytest tests/unit/

.PHONY: test-integration
test-integration: $(VENV_DIR)/activate ## Run integration tests only
	uv run pytest tests/integration/

# --no-cov on the tiers below: the coverage floor in pyproject.toml's addopts
# applies to every pytest run. These tiers exercise a subset of the code and
# skip entirely when Docker is unavailable, so enforcing the floor here would
# fail the target on any machine without a running stack.
.PHONY: test-system
test-system: $(VENV_DIR)/activate ## Run system tests (requires Docker)
	uv run pytest tests/system/ --no-cov

.PHONY: test-ui
test-ui: $(VENV_DIR)/activate ## Run UI tests with Playwright (requires Docker)
	uv run pytest tests/ui/ --no-cov