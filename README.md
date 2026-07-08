# MIME Service

## Description

Simple FastAPI service using Google Magika to determine file MIME types. The server processes the given file in chunks. There are two criteria to stop processing:

- Magika has a result and the score passes the threshold
- the given memory limit has been reached

The result is a success if the Magika score surpasses the threshold. The result is not a success if either the memory limit is reached or Magika does not have a result. The response will still contain MIME type, score and other values in the first case. Otherwise, the data is worthless (e.g. `mime_type=n/a`, `score=-1.0`).

## Endpoints

Start the server and open `/docs` for the OpenAPI spec.

## Settings

There are different environment variables that can be set:

- `MIMESVC_THRESHOLD`: 0.0-1.0; detection score threshold; the lower the faster, the higher the more precise
- `MIMESVC_BUFFER_SIZE`: buffer size in bytes; used for reading & checking the file
- `MIMESVC_MEM_LIMIT`: memory limit in bytes; file processing stops if the limit has been reached

## Tasks

- `uv run fastapi dev`
- `uv run pytest`
- `uv run coverage run -m pytest`
- `uv run coverage report`

## Docker/Podman Compose

Use the following command to start Traefik, MIME service, Prometheus & Grafana.

- `docker compose --profile obs up`

After the containers have started, call the service via `http://mime.docker.localhost:8080/mime`. For the sake of simplicity there is no HTTPS support.

Grafana can be reached on `http://localhost:3000`. Use `admin`/`admin` to login. There is a dashboard which shows the API calls that pass Traefik. Prometheus can be reached on `http://localhost:9090`.

## API Testing

The folder `api_tests` contains test script(s). Run `uv run api_tests/main.py` to send requests to the mime service managed by docker compose. Target URL and repetitions can be adjusted (for options use `-h`).

- `main.py` use aiohttp
- `main_threads.py` use threads

Without an optional URL, the tests run against the docker compose service. In case of using `uv run fastapi dev`:

- `uv run main.py -u http://localhost:8000/mime -r 20`

Also see [README.md](api_tests/files/README.md).
