# SQola1 – Software Quality Assignment (FastAPI)

This repository contains a small CRUD REST API (Task Manager) implemented with Python + FastAPI.  
It includes automated tests (unit + integration), coverage reporting, HTTP endpoint test scripts, and load testing results.

## Project Overview
- Entity: `Task`
- Endpoints (CRUD):
  - `POST /api/tasks`
  - `GET /api/tasks`
  - `GET /api/tasks/{id}`
  - `PUT /api/tasks/{id}`
  - `DELETE /api/tasks/{id}`
- Health endpoint:
  - `GET /health`

## Tech Stack
- Python + FastAPI + Uvicorn
- Testing: pytest, FastAPI TestClient
- Coverage: pytest-cov (HTML report generated in `htmlcov/`)
- Manual endpoint tests: VS Code REST Client (`http/tasks.http`)
- Load testing: Locust (`locust/locustfile.py`) + CSV exports (`locust/results_*`)

## Setup (Windows PowerShell)
From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
