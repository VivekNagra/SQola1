# SQola1 – Software Quality Assignment (FastAPI)

This repository contains a small CRUD REST API (Task Manager) implemented with Python + FastAPI.
It includes automated tests (unit + integration), coverage reporting, HTTP endpoint test scripts, and load testing results.

## Requirement Mapping (Where to Find Evidence)
- CRUD REST API: `app/` (FastAPI application)
- Unit tests: `tests/unit/`
- Integration tests (>= 3): `tests/integration/`
- Coverage >= 80%: enforced via pytest-cov (see `pyproject.toml`), HTML report in `htmlcov/index.html`
- Manual endpoint tests: `http/tasks.http` (VS Code REST Client)
- Load testing (50–100 users): `locust/locustfile.py` + results in `locust/results_*_stats.csv`
- Final report (Test Strategy + Test Plan + Reflection): `SQola1_Report.docx` (added at submission)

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
```

## Run the API
```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

you should now be able to visit: http://127.0.0.1:8000/docs

## Run tests
run the testing with command: **pytest** which should generate a report in the terminal 

## Manual Endpoint Testing 

Start the API. file http/tasks.http 

Click “Send Request” above each request block and verify status codes and response payloads.

## Load Testin using Locust
Start API 
```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```
dummy data to seed tasks:
```powershell
for ($i=1; $i -le 100; $i++) {
  $body = @{ title="Task $i"; description="Seed"; status="TODO" } | ConvertTo-Json
  Invoke-RestMethod -Method Post -Uri "http://127.0.0.1:8000/api/tasks" -ContentType "application/json" -Body $body | Out-Null
}
```

### To test we will use 50 and 100 concurrent users with locust:
50 users:
```powershell
locust -f .\locust\locustfile.py --headless -u 50 -r 10 -t 1m --host http://127.0.0.1:8000 --csv=.\locust\results_50u
```
100 users: 
```powershell
locust -f .\locust\locustfile.py --headless -u 100 -r 10 -t 1m --host http://127.0.0.1:8000 --csv=.\locust\results_100u
```
you should now see the two .csv files under the locust folder

## Limitations
This is  in-memory repository, in real case we would have persist the data to a database, and this is all run localhost. 


