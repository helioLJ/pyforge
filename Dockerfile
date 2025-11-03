# Builder stage
FROM ghcr.io/astral-sh/uv:latest AS builder
WORKDIR /app
COPY pyproject.toml .
RUN uv sync --frozen

# Runtime
FROM python:3.14-slim
WORKDIR /app
COPY --from=builder /root/.cache/uv /root/.cache/uv
COPY ./src ./src
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app
EXPOSE 8000
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]