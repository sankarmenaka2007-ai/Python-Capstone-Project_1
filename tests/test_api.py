import os
import tempfile
import unittest
from app import create_app
from database import init_db

class StudentApiTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        db_path = os.path.join(self.temp_dir.name, "test.db")
        app = create_app()
        app.config.update(TESTING=True, DATABASE=db_path, API_KEY="test-key")
        init_db(db_path)
        self.client = app.test_client()
        self.headers = {"X-API-Key": "test-key", "Content-Type": "application/json"}

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)

    def test_create_and_read_student(self):
        created = self.client.post("/students", headers=self.headers, json={
            "name": "Test Student", "email": "test@example.com", "course": "Python"
        })
        self.assertEqual(created.status_code, 201)
        student_id = created.get_json()["student"]["id"]
        fetched = self.client.get(f"/students/{student_id}", headers=self.headers)
        self.assertEqual(fetched.status_code, 200)
        self.assertEqual(fetched.get_json()["name"], "Test Student")

    def test_auth_required(self):
        response = self.client.get("/students")
        self.assertEqual(response.status_code, 401)

if __name__ == "__main__":
    unittest.main()
