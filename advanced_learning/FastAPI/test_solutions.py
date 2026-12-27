import unittest

from fastapi.testclient import TestClient

from .solutions.hello_api import app as hello_app
from .solutions.tasks_api import app as tasks_app
from .solutions.tasks_api import next_task_id, tasks
from .solutions.validation_api import app as validation_app


class FastAPISolutionsTests(unittest.TestCase):
    def setUp(self):
        tasks.clear()

    def test_hello_routes(self):
        client = TestClient(hello_app)

        self.assertEqual(client.get("/").json()["message"], "Hello, FastAPI")
        self.assertEqual(client.get("/health").json(), {"status": "ok"})

    def test_tasks_crud(self):
        client = TestClient(tasks_app)

        created = client.post("/tasks", params={"title": "Learn FastAPI"})
        self.assertEqual(created.status_code, 201)

        task_id = created.json()["id"]
        self.assertEqual(client.get(f"/tasks/{task_id}").status_code, 200)
        self.assertEqual(client.get("/tasks").json()[0]["title"], "Learn FastAPI")
        self.assertEqual(client.delete(f"/tasks/{task_id}").status_code, 204)
        self.assertEqual(client.get(f"/tasks/{task_id}").status_code, 404)

    def test_validation_and_http_errors(self):
        client = TestClient(validation_app)

        valid = client.post(
            "/users",
            json={"name": "Alex", "email": "alex@example.com", "age": 20},
        )
        invalid = client.post(
            "/users",
            json={"name": "A", "email": "bad", "age": 16},
        )

        self.assertEqual(valid.status_code, 201)
        self.assertEqual(invalid.status_code, 422)


if __name__ == "__main__":
    unittest.main()
