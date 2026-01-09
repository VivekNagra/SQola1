# Software Quality - Assignment: API Testing, Coverage, and Benchmarking

This project implements a simple CRUD REST API (Task Manager) and includes:
- Unit tests + integration tests
- >= 80% code coverage report
- HTTP endpoint test scripts
- Basic load testing with JMeter
- Test Strategy + Test Plan
- Reflection (max 1 A4)

## Setup (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
