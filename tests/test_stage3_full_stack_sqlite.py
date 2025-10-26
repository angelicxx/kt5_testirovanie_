def test_full_stack_sqlite_crud(client_full_stack):
    # Add two tasks
    r1 = client_full_stack.post("/tasks", json={"title": "Task A"})
    r2 = client_full_stack.post("/tasks", json={"title": "Task B"})
    assert r1.status_code == 201 and r2.status_code == 201

    # List
    r = client_full_stack.get("/tasks")
    tasks = r.get_json()
    assert [t["title"] for t in tasks] == ["Task A", "Task B"]

    # Toggle one
    task_id = tasks[0]["id"]
    r = client_full_stack.patch(f"/tasks/{task_id}")
    assert r.status_code == 200
    assert r.get_json()["done"] is True

    # Delete another
    r = client_full_stack.delete(f"/tasks/{tasks[1]['id']}")
    assert r.status_code == 200

    # Final list should have exactly one task done=True
    r = client_full_stack.get("/tasks")
    final = r.get_json()
    assert len(final) == 1 and final[0]["done"] is True
