import os
import unittest

os.environ["DB_PATH"] = "test_students.db"
from app import app

class HomeTest(unittest.TestCase):
    def test_home(self):
        response = app.test_client().get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Student Management System", response.data)

if __name__ == "__main__":
    unittest.main()