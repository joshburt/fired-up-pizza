# ──────────────────────────────────────────────────────────────────────────────
# Makefile — Thin dispatcher
# ──────────────────────────────────────────────────────────────────────────────
# Logic lives in shared/*.mk.  See `make help` for available targets.

SHELL := /bin/bash

include shared/helper.mk
include shared/python.mk
include shared/testing.mk
include shared/database.mk
include shared/docker.mk

# ── Pipeline gate ────────────────────────────────────────────────────────────
.PHONY: pr-ready
pr-ready: format lint typecheck security test ## Run the full pre-commit pipeline (format → lint → typecheck → security → test)

# ── Setup hooks ──────────────────────────────────────────────────────────────
.PHONY: setup-hooks
setup-hooks: ## Enable git hooks from .githooks/
	git config core.hooksPath .githooks