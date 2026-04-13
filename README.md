# RAG Service

A Python REST API that provides RAG (Retrieval-Augmented Generation) as a service. Stores and searches product data using vector embeddings, with LLM-powered answers.

## First time setup

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Copy the example env and fill in your values:

```bash
cp .env.example .env
```

## Environment variables

| Variable | Description |
|---|---|
| `OPEN_AI_API_KEY` | Your OpenAI API key |
| `PORT` | Port the server runs on (default: `8937`) |

## Managing stores

Stores are managed locally via the `manage_stores.py` script. Each store gets a unique API key that the WordPress/Shopify plugin uses to authenticate.

```bash
# Create a store and get its API key
.venv/bin/python manage_stores.py create <store_id>

# List all stores and their keys
.venv/bin/python manage_stores.py list

# Delete a store
.venv/bin/python manage_stores.py delete <store_id>
```

Store data is saved in `stores.json`.

## Run the server

```bash
.venv/bin/python -m app.main
```

> **Important:** Do not run with `.venv/bin/uvicorn app.main:app` directly — that bypasses the config and defaults to port 8000.

Server will be available at `http://localhost:8937`.

Interactive API docs (auto-generated): `http://localhost:8937/docs`
