# ──────────────────────────────────────────────────────────────────────────────
# Dockerfile — Multi-stage build
# ──────────────────────────────────────────────────────────────────────────────
# Builder stage: build the wheel.  Runtime stage: install only the wheel.
# No source tree is copied into the runtime image.

# ── Builder ──────────────────────────────────────────────────────────────────
FROM ghcr.io/astral-sh/uv:0.6.10 AS builder

WORKDIR /build

# Install the project dependencies and build the wheel
COPY pyproject.toml ./
COPY src/ ./src/
RUN uv build --wheel

# ── Runtime ──────────────────────────────────────────────────────────────────
FROM python:3.11-slim-bookworm AS runtime

# Create a non-root user
RUN groupadd --gid 1000 app && \
    useradd --uid 1000 --gid app --shell /bin/bash --create-home app

WORKDIR /app

# Copy only the wheel from the builder stage
COPY --from=builder /build/dist/*.whl /tmp/

# Install the wheel (no build dependencies, no source tree)
RUN pip install --no-cache-dir /tmp/*.whl && \
    rm /tmp/*.whl

# Switch to the non-root user
USER app:app

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" || exit 1

EXPOSE 8000

# Default command: run uvicorn serving the application
CMD ["uvicorn", "fired_up_pizza.api.app:create_app_from_settings", "--host", "0.0.0.0", "--port", "8000"]