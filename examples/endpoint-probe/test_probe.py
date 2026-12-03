import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from probe import probe, summarize


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200 if self.path == "/health" else 503)
        self.end_headers()

    def log_message(self, *_):
        pass


class ProbeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = "http://127.0.0.1:" + str(cls.server.server_port)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

    def test_health(self):
        self.assertTrue(probe(self.base + "/health")["ok"])

    def test_failure(self):
        result = probe(self.base + "/fail")
        self.assertFalse(result["ok"])
        self.assertEqual(result["status"], 503)

    def test_invalid_scheme(self):
        with self.assertRaises(ValueError):
            probe("file:///tmp/example")

    def test_summary(self):
        result = summarize([{"ok": True, "latency_ms": 10},
                            {"ok": True, "latency_ms": 20},
                            {"ok": False, "latency_ms": 500}])
        self.assertEqual(result["median_ms"], 15)
        self.assertEqual(result["p95_ms"], 20)
        self.assertEqual(result["failures"], 1)

    def test_empty(self):
        self.assertIsNone(summarize([])["p95_ms"])


if __name__ == "__main__":
    unittest.main()
