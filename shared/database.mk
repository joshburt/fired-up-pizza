# ──────────────────────────────────────────────────────────────────────────────
# database.mk — Alembic migration targets
# ──────────────────────────────────────────────────────────────────────────────

.PHONY: db-upgrade
db-upgrade: $(VENV_DIR)/activate ## Apply all pending migrations
	uv run alembic upgrade head

.PHONY: db-downgrade
db-downgrade: $(VENV_DIR)/activate ## Revert the last migration
	uv run alembic downgrade -1

.PHONY: db-revision
db-revision: $(VENV_DIR)/activate ## Create a new migration (usage: make db-revision MESSAGE="description")
	uv run alembic revision --autogenerate -m "$(MESSAGE)"

.PHONY: db-current
db-current: $(VENV_DIR)/activate ## Show the current migration revision
	uv run alembic current

.PHONY: db-history
db-history: $(VENV_DIR)/activate ## Show migration history
	uv run alembic history