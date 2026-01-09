from __future__ import annotations


def test_health_endpoint(client) -> None:
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_create_and_get_task(client) -> None:
    create_res = client.post(
        "/api/tasks",
        json={"title": "Write tests", "description": "Add unit + integration tests", "status": "TODO"},
    )
    assert create_res.status_code == 201
    created = create_res.json()
    assert created["id"] == 1
    assert created["title"] == "Write tests"

    get_res = client.get("/api/tasks/1")
    assert get_res.status_code == 200
    got = get_res.json()
    assert got["id"] == 1
    assert got["title"] == "Write tests"


def test_list_tasks(client) -> None:
    client.post("/api/tasks", json={"title": "Task A"})
    client.post("/api/tasks", json={"title": "Task B"})

    res = client.get("/api/tasks")
    assert res.status_code == 200
    data = res.json()
    assert isinstance(data, list)
    assert len(data) == 2
    assert data[0]["title"] == "Task A"
    assert data[1]["title"] == "Task B"


def test_update_task(client) -> None:
    client.post("/api/tasks", json={"title": "Old title", "status": "TODO"})

    res = client.put("/api/tasks/1", json={"title": "New title", "status": "IN_PROGRESS"})
    assert res.status_code == 200
    updated = res.json()
    assert updated["title"] == "New title"
    assert updated["status"] == "IN_PROGRESS"


def test_delete_task_returns_204(client) -> None:
    client.post("/api/tasks", json={"title": "To be deleted"})
    res = client.delete("/api/tasks/1")
    assert res.status_code == 204
    assert res.text == ""  # No content

    # Ensure it is gone
    res2 = client.get("/api/tasks/1")
    assert res2.status_code == 404


def test_get_unknown_task_returns_404(client) -> None:
    res = client.get("/api/tasks/999")
    assert res.status_code == 404
