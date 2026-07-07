FROM python:3.14.6-slim-trixie@sha256:63a4c7f612a00f92042cbdcc7cdc6a306f38485af0a200b9c89de7d9b1607d15

COPY --from=ghcr.io/astral-sh/uv:0.11.24 /uv /uvx /bin/

COPY . docker/ready.py /app/

RUN useradd --system -U nonroot
ENV UV_NO_DEV=1

WORKDIR /app
RUN uv sync --frozen --no-cache

USER nonroot
CMD ["/app/.venv/bin/fastapi", "run", "app/main.py", "--port", "8000", "--host", "0.0.0.0"]
