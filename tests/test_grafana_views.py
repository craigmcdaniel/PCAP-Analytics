import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

CID = "00000000-0000-4000-8000-000000000001"


class GrafanaViewTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "manifests").mkdir()
        (self.root / "output").mkdir()
        (self.root / "manifests" / (CID + ".json")).write_text(json.dumps(
            {"id": CID, "status": "complete", "sha256": "a" * 64}))
        def write(suffix, rows):
            (self.root / "output" / (CID + suffix)).write_text(
                "".join(json.dumps({"capture_id": CID, **r}) + "\n" for r in rows))
        write(".seconds.jsonl", [{"bucket_epoch": t, "packets": 1, "frame_bytes": 42}
                                  for t in (10, 11, 20, 10000)])
        write(".jsonl", [{"frame.number": "1", "frame.time_epoch": "10.123456789",
                          "frame.len": "42", "_ws.col.Protocol": "ARP", "ip.src": "private"},
                         {"frame.number": "2", "frame.time_epoch": "11.000000000",
                          "frame.len": "42", "_ws.col.Protocol": "UDP"}])
        write(".http.jsonl", [{"request_epoch": "10.1", "response_epoch": "11.1",
                              "request_frame": "1", "response_frame": "2", "method": "GET",
                              "response_code": "200", "observed_latency_seconds": "1.0"}])

    def reader(self):
        self.assertIsNotNone(importlib.util.find_spec("processor.grafana_views"), "Grafana views missing")
        from processor.grafana_views import view
        return view

    def test_overview_and_point_linked_views(self):
        view = self.reader()
        overview = view(self.root, CID, "overview", 10000, 11000, 0)
        self.assertEqual(overview, [{"bucket_epoch": 10, "packets": 1, "frame_bytes": 42}])
        frames = view(self.root, CID, "frames", 10000, 12000, 10000)
        self.assertEqual(frames[0], {"frame": 1, "epoch": "10.123456789", "length": 42, "protocol": "ARP"})
        self.assertNotIn("private", json.dumps(frames))
        http = view(self.root, CID, "http", 10000, 12000, 10000)
        self.assertEqual(http[0]["request_frame"], 1)
        self.assertEqual(http[0]["latency_seconds"], 1.0)

    def test_first_point_and_window_change(self):
        view = self.reader()
        self.assertEqual(view(self.root, CID, "point", 10000, 12000, 0)[0]["second"], 10)
        self.assertEqual(view(self.root, CID, "point", 20000, 21000, 10000)[0]["second"], 20)
        self.assertEqual(view(self.root, CID, "point", 30000, 31000, 0), [])

    def test_overview_bounds_and_invalid_windows(self):
        view = self.reader()
        self.assertLessEqual(len(view(self.root, CID, "overview", 0, 20000000, 0)), 500)
        with self.assertRaises(ValueError):
            view(self.root, CID, "overview", 2000, 1000, 0)
        with self.assertRaises(ValueError):
            view(self.root, "../bad", "frames", 10000, 12000, 10000)


if __name__ == "__main__":
    unittest.main()
