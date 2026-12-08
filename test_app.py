import unittest

from app import app


class HealthTests(unittest.TestCase):
    def test_health(self):
        with app.test_client() as client:
            response = client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"status": "ok", "message": "Health check passed."})


if __name__ == "__main__":
    unittest.main()