import http.client
import json
import threading
import unittest

from allocator import allocate_memory, compare_all_strategies
from server import create_server


class TestMemoryAllocationStrategies(unittest.TestCase):
    def setUp(self):
        self.blocks = [100, 500, 200, 300, 600]
        self.processes = [212, 417, 112, 426]

    def test_first_fit(self):
        res = allocate_memory(self.blocks, self.processes, "first_fit")
        assigned = [a["block_id"] for a in res["allocations"]]
        self.assertEqual(assigned, [2, 5, 2, None])
        self.assertEqual(res["allocated_count"], 3)
        self.assertEqual(res["unallocated_count"], 1)

    def test_best_fit(self):
        res = allocate_memory(self.blocks, self.processes, "best_fit")
        assigned = [a["block_id"] for a in res["allocations"]]
        self.assertEqual(assigned, [4, 2, 3, 5])
        self.assertEqual(res["allocated_count"], 4)
        self.assertEqual(res["unallocated_count"], 0)
        self.assertEqual(res["external_fragmentation_kb"], 0)

    def test_worst_fit(self):
        res = allocate_memory(self.blocks, self.processes, "worst_fit")
        assigned = [a["block_id"] for a in res["allocations"]]
        self.assertEqual(assigned, [5, 2, 5, None])
        self.assertEqual(res["allocated_count"], 3)

    def test_comparison_picks_best_fit(self):
        comp = compare_all_strategies(self.blocks, self.processes)
        self.assertEqual(comp["best_strategy"], "best_fit")


class TestMemoryHTTPServer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = create_server("127.0.0.1", 0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def test_health_and_compare_api(self):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            conn.request("GET", "/api/health")
            r1 = conn.getresponse()
            self.assertEqual(r1.status, 200)
            self.assertEqual(json.loads(r1.read().decode("utf-8"))["status"], "ok")

            payload = json.dumps({"blocks": [100, 500, 200, 300, 600], "processes": [212, 417, 112, 426]})
            conn.request("POST", "/api/compare", body=payload, headers={"Content-Type": "application/json"})
            r2 = conn.getresponse()
            self.assertEqual(r2.status, 200)
            data = json.loads(r2.read().decode("utf-8"))
            self.assertEqual(data["best_strategy"], "best_fit")
        finally:
            conn.close()


if __name__ == "__main__":
    unittest.main()
