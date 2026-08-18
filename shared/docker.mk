# ──────────────────────────────────────────────────────────────────────────────
# docker.mk — Container targets
# ──────────────────────────────────────────────────────────────────────────────

.PHONY: compose-up
compose-up: ## Start the container stack (app + postgres)
	docker compose up -d --build

.PHONY: compose-down
compose-down: ## Stop and remove the container stack
	docker compose down -v