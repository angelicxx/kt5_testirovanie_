def test_controller_service_with_repo_stub_flow(client_with_repo_stub):
    # Initially empty
    r = client_with_repo_stub.get("/tasks")
    assert r.status_code == 200
    assert r.get_json() == []

    # Add valid task
    r = client_with_repo_stub.post("/tasks", json={"title": "Write tests"})
    assert r.status_code == 201
    task = r.get_json()
    task_id = task["id"]

    # Toggle
    r = client_with_repo_stub.patch(f"/tasks/{task_id}")
    assert r.status_code == 200
    assert r.get_json()["done"] is True

    # Delete
    r = client_with_repo_stub.delete(f"/tasks/{task_id}")
    assert r.status_code == 200
    assert r.get_json()["status"] == "deleted"
