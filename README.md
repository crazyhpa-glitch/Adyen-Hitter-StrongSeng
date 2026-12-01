# Adyen Hitter

A minimal full-stack web app template: a FastAPI backend serving a JSON API and a vanilla HTML/CSS/JS frontend, ready to extend.

## Structure

```
app/
  main.py          FastAPI app: /api/health, /api/items CRUD, serves index.html
  static/
    index.html     Single-page frontend
    styles.css
    app.js
tests/
  test_api.py      API tests (pytest + TestClient)
requirements.txt       Runtime dependencies
requirements-dev.txt   Test dependencies
```

## Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000. Interactive API docs: http://127.0.0.1:8000/docs

## Test

```bash
pip install -r requirements.txt -r requirements-dev.txt
pytest
```

## Extend

- Add endpoints in `app/main.py` (or split into routers as it grows).
- Add UI in `app/static/` — the frontend talks to the API with plain `fetch`.
- Replace the in-memory store in `app/main.py` with a database when needed.
