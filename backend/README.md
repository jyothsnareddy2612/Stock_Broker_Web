# Backend

Flat backend structure based on your preferred format:

- `src/api`
- `src/api/graphql`
- `src/core`
- `src/data`
- `src/db`
- `src/schemas`
- `src/services`
- `src/main.py`

## Install

```bash
cd backend
uv sync
```

## Run HTTP API

```bash
uv run uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

## Run gRPC server

```bash
uv run python -m src.services.grpc_server
```

## OpenSearch

Set `OPENSEARCH_URL` in `.env`, then seed the stock index:

```bash
uv run python -m src.ingestion.seed_opensearch
```
