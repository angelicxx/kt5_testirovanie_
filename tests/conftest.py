import pytest
from app import create_app

@pytest.fixture
def client_with_service_stub():
    # Stage 1: real controller + stub service
    class ServiceStub:
        def __init__(self):
            self._tasks = [{"id": 1, "title": "stub-task", "done": False}]
        def list_tasks(self):
            from types import SimpleNamespace
            return [SimpleNamespace(**t) for t in self._tasks]
        def add_task(self, title: str):
            if not (title or "").strip():
                raise ValueError("Title must not be empty")
            new = {"id": 2, "title": title.strip(), "done": False}
            self._tasks.append(new)
            from types import SimpleNamespace
            return SimpleNamespace(**new)
        def toggle_done(self, task_id: int):
            for t in self._tasks:
                if t["id"] == task_id:
                    t["done"] = not t["done"]
                    from types import SimpleNamespace
                    return SimpleNamespace(**t)
            return None
        def delete_task(self, task_id: int):
            before = len(self._tasks)
            self._tasks = [t for t in self._tasks if t["id"] != task_id]
            return len(self._tasks) != before

    app = create_app(repo=None, service=ServiceStub())
    app.testing = True
    with app.test_client() as client:
        yield client

@pytest.fixture
def client_with_repo_stub():
    # Stage 2: real controller + real service + stub repository
    class RepoStub:
        def __init__(self):
            self._id = 1
            self._tasks = {}
        def list_tasks(self):
            from app.models import Task
            return [Task(id=i, title=t["title"], done=t["done"]) for i, t in sorted(self._tasks.items())]
        def add_task(self, title: str):
            from app.models import Task
            self._id += 1
            self._tasks[self._id] = {"title": title, "done": False}
            return Task(id=self._id, title=title, done=False)
        def toggle_done(self, task_id: int):
            from app.models import Task
            t = self._tasks.get(task_id)
            if not t: return None
            t["done"] = not t["done"]
            return Task(id=task_id, title=t["title"], done=t["done"])
        def delete_task(self, task_id: int):
            return self._tasks.pop(task_id, None) is not None

    app = create_app(repo=RepoStub(), service=None)
    app.testing = True
    with app.test_client() as client:
        yield client

@pytest.fixture
def client_full_stack(tmp_path):
    # Stage 3: full stack with SQLite database file
    db_path = str(tmp_path / "test.db")
    app = create_app(database_path=db_path)
    app.testing = True
    with app.test_client() as client:
        yield client
