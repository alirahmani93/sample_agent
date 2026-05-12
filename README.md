# Time app (demo SPA)

Full-stack demo: live local clock in the browser and a FastAPI endpoint that returns the current UTC timestamp.

## Backend (FastAPI)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Health check in another terminal:

```bash
curl -s http://127.0.0.1:8000/api/time
```

Tests:

```bash
cd backend
pytest
```

## Frontend (React + Vite + TypeScript)

With the backend running on port 8000, start the dev server (Vite proxies `/api` to the backend):

```bash
cd frontend
npm install
npm run dev
```

Open the URL printed in the terminal (typically `http://localhost:5173`).

Production build:

```bash
cd frontend
npm run build
npm run preview
```

## Requirements summary

| Part     | Stack                          |
|---------|---------------------------------|
| API     | Python 3.12+, FastAPI, Pydantic |
| UI      | React 19, TypeScript, Vite 6    |
| Tests   | pytest, FastAPI TestClient      |
