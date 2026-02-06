# Stage 1: Builder
# Use the official uv image to install dependencies
FROM python:3.12-slim AS builder

WORKDIR /app

# Install uv
RUN pip install uv

# Enable bytecode compilation
ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy

# Copy dependency files
COPY pyproject.toml uv.lock ./

# Install dependencies (no project root yet)
RUN uv sync --frozen --no-install-project

# Stage 2: Runtime
# Use a clean Python slim image
FROM python:3.12-slim

WORKDIR /app

# Create a non-root user (Lethal Trifecta Security)
RUN useradd -m -u 1000 appuser

# Copy environment from builder
COPY --from=builder /app/.venv /app/.venv

# Update PATH to use the virtual environment
ENV PATH="/app/.venv/bin:$PATH"

# Copy application code
COPY app ./app
COPY tests ./tests
COPY pyproject.toml .

# Create persistent volume directory with correct permissions
RUN mkdir -p /app/ledger && chown -R appuser:appuser /app/ledger

# Switch to non-root user
USER appuser

# Default command (can be overridden)
CMD ["python", "-m", "app.main"]
