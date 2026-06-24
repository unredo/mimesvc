FROM python:3.14-slim-trixie@sha256:44dd04494ee8f3b538294360e7c4b3acb87c8268e4d0a4828a6500b1eff50061

COPY --from=ghcr.io/astral-sh/uv:0.11.24 /uv /uvx /bin/

COPY . /app

RUN useradd --system nonroot
ENV UV_NO_DEV=1

WORKDIR /app
RUN uv sync --frozen --no-cache

USER nonroot
CMD ["/app/.venv/bin/fastapi", "run", "app/main.py", "--port", "80", "--host", "0.0.0.0"]
