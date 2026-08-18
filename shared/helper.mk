# ──────────────────────────────────────────────────────────────────────────────
# helper.mk — Colour variables, help target, and utility macros
# ──────────────────────────────────────────────────────────────────────────────

BLUE   := \033[1;34m
GREEN  := \033[1;32m
YELLOW := \033[1;33m
CYAN   := \033[1;36m
RED    := \033[1;31m
NC     := \033[0m

VENV_DIR ?= .venv

# ── Help (default goal) ──────────────────────────────────────────────────────
# Discovers targets with ## comments across Makefile and shared/*.mk
.DEFAULT_GOAL := help

.PHONY: help
help:
	@grep -hE '^[a-zA-Z0-9_.-]+:.*##' $(MAKEFILE_LIST) \
		| sort \
		| awk 'BEGIN {FS = ":.*## "}; {printf "$(CYAN)%-30s$(NC) %s\n", $$1, $$2}'