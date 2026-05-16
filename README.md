# Changi Gate Walking Calculator

React + FastAPI version of the Changi gate walking-time calculator.

## What Changed

- The original `changi-gate-walking-calculator.html` is a single static file that stores the gate data, route calculation, map image, and marker rendering in browser JavaScript.
- This version separates the app into:
  - `frontend`: React UI, map display, dropdowns, loading/error states, and marker overlay.
  - `backend`: FastAPI service that imports `Door 4 Walking Time.py` and performs the walking-time calculation in Python.
- The React frontend does not calculate routes. It calls the backend API.
- Distance is returned as `null` because the Python source stores walking time only.

## Project Structure

```text
changi-gate-walking-calculator/
  backend/
    Door 4 Walking Time.py
    main.py
    requirements.txt
    walking_time_service.py
  frontend/
    src/
      assets/
      components/
      data/
      services/
      App.jsx
      main.jsx
      styles.css
    index.html
    package.json
    vite.config.js
```

## Backend Setup

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload
```

The backend runs at `http://127.0.0.1:8000`.

Available endpoints:

- `GET /api/health`
- `GET /api/gates`
- `POST /api/calculate`

Example request:

```json
{
  "start_gate": "F33",
  "end_gate": "F35"
}
```

## Frontend Setup

Open a second terminal:

```powershell
cd frontend
npm install
npm run dev
```

The frontend runs at `http://localhost:5173`.

Vite proxies `/api` requests to `http://127.0.0.1:8000`, so the backend should be running first.

For a production build that calls a separately hosted API, set `VITE_API_BASE_URL`:

```powershell
$env:VITE_API_BASE_URL="https://your-api-host.example.com"
npm run build
```

## GitHub Actions and Pages Deployment

This repo includes two GitHub Actions workflows:

- `.github/workflows/ci.yml` builds the React frontend and runs a FastAPI calculator smoke test.
- `.github/workflows/deploy-pages.yml` deploys `frontend/dist` to GitHub Pages on pushes to `main`.

Before the Pages workflow can publish:

1. In GitHub, open the repository settings.
2. Go to **Pages** and set the source to **GitHub Actions**.
3. Add a repository variable named `VITE_API_BASE_URL` when the FastAPI backend is hosted.

The Pages workflow sets `VITE_BASE_PATH` to `/${{ github.event.repository.name }}/`, which lets Vite build correctly for a GitHub project page URL.

## Backend CORS Configuration

The backend allows local Vite development origins by default. For a hosted frontend, set a comma-separated `CORS_ORIGINS` value on the backend host:

```powershell
$env:CORS_ORIGINS="https://your-github-username.github.io"
uvicorn main:app --host 0.0.0.0 --port 8000
```

## Assumptions

- FastAPI is used because there was no existing backend framework.
- Vite React is used because the app is small and local-first.
- The copied backend `Door 4 Walking Time.py` is the source of truth for route timing.
- Same-gate calculations are valid and return `0 sec` with a single combined marker.
- The existing HTML file remains untouched as a reference and fallback.
