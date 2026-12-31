"""Run with python -m unittest discover -v."""
import unittest

from fastapi.testclient import TestClient

from health_probe_app import create_app


class HealthProbeTests(unittest.TestCase):
    def test_live_does_not_depend_on_index(self):
        client = TestClient(create_app(lambda: False))
        response = client.get("/live")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "alive"})

    def test_ready_when_index_is_available(self):
        client = TestClient(create_app(lambda: True))
        response = client.get("/ready")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ready"})

    def test_unavailable_index_returns_503(self):
        client = TestClient(create_app(lambda: False))
        response = client.get("/ready")
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {"status": "not_ready"})

    def test_dependency_exception_returns_503_without_details(self):
        def unavailable():
            raise RuntimeError("internal dependency detail")

        client = TestClient(create_app(unavailable))
        response = client.get("/ready")
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {"status": "not_ready"})


if __name__ == "__main__":
    unittest.main()
