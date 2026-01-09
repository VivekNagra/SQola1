from __future__ import annotations

from locust import HttpUser, task, between


class TaskApiUser(HttpUser):
    """
    Locust load test user for the Task Manager API.

    Best practice notes:
    - We focus on a stable, idempotent endpoint (GET /api/tasks) for consistent results.
    - We use a small wait_time to simulate realistic think-time instead of maxing the server unrealistically.
    """
    wait_time = between(0.1, 0.5)

    @task(10)
    def list_tasks(self) -> None:
        with self.client.get("/api/tasks", name="GET /api/tasks", catch_response=True) as res:
            if res.status_code != 200:
                res.failure(f"Expected 200, got {res.status_code}")
                return
            
            try:
                data = res.json()
                if not isinstance(data, list):
                    res.failure("Response is not a JSON array")
            except Exception as ex:
                res.failure(f"Invalid JSON: {ex}")

    @task(1)
    def health(self) -> None:
   
        self.client.get("/health", name="GET /health")
