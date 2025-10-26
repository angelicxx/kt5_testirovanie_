def test_list_tasks_with_service_stub(client_with_service_stub):
    resp = client_with_service_stub.get("/tasks")
    assert resp.status_code == 200
    data = resp.get_json()
    assert isinstance(data, list)
    assert data[0]["title"] == "stub-task"

def test_add_task_validation_from_controller_path(client_with_service_stub):
    # Controller should surface service validation error as 400
    resp = client_with_service_stub.post("/tasks", json={"title": "   "})
    assert resp.status_code == 400
    body = resp.get_json()
    assert "Title must not be empty" in body["error"]

def test_add_task_success_with_service_stub(client_with_service_stub):
    resp = client_with_service_stub.post("/tasks", json={"title": "Read book"})
    assert resp.status_code == 201
    body = resp.get_json()
    assert body["title"] == "Read book"
