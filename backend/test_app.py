import unittest

from app import app


class ApiTest(unittest.TestCase):
    def test_health(self):
        response = app.test_client().get("/api/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"status": "ok"})

    def test_pending(self):
        for url in ("/api/chef/chat", "/api/scan"):
            with self.subTest(url=url):
                response = app.test_client().post(url, json={})
                self.assertEqual(response.status_code, 501)
                self.assertEqual(response.json["error"]["requestId"],
                                 response.headers["X-Request-ID"])
