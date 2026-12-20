import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

CID = "00000000-0000-4000-8000-000000000001"


class ExplorerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / "manifests").mkdir()
        (self.root / "output").mkdir()
        self.manifest = self.root / "manifests" / (CID + ".json")
        self.manifest.write_text(json.dumps({"id": CID, "status": "complete", "sha256": "a" * 64}))
        def write(name, rows):
            (self.root / "output" / name).write_text("".join(json.dumps(r) + "\n" for r in rows))
        write(CID + ".seconds.jsonl", [
            {"capture_id": CID, "bucket_epoch": t, "packets": 1, "frame_bytes": 42}
            for t in (10, 11, 20)])
        write(CID + ".jsonl", [
            {"capture_id": CID, "frame.number": str(n), "frame.time_epoch": t,
             "frame.len": "42", "_ws.col.Protocol": "ARP", "ip.src": "private"}
            for n, t in ((1, "10.123456789"), (2, "10.999999999"), (3, "11.000000000"))])

    def reader(self):
        self.assertIsNotNone(importlib.util.find_spec("processor.explorer"),
                             "Explorer reader is missing")
        from processor.explorer import read_page
        return read_page

    def test_timeline_paginates_with_provenance(self):
        read = self.reader()
        first = read(self.root, CID, "timeline", "limit=2")
        self.assertEqual([x["bucket_epoch"] for x in first["items"]], [10, 11])
        self.assertEqual(first["source_sha256"], "a" * 64)
        self.assertEqual(first["next_after"], 11)
        last = read(self.root, CID, "timeline", "limit=2&after=11")
        self.assertEqual([x["bucket_epoch"] for x in last["items"]], [20])
        self.assertIsNone(last["next_after"])

    def test_frames_are_bounded_metadata_for_selected_second(self):
        read = self.reader()
        first = read(self.root, CID, "frames", "second=10&limit=1")
        self.assertEqual(first["items"], [{"frame": 1, "epoch": "10.123456789",
                                         "length": 42, "protocol": "ARP"}])
        self.assertEqual(first["next_after"], 1)
        last = read(self.root, CID, "frames", "second=10&limit=1&after=1")
        self.assertEqual(last["items"][0]["frame"], 2)
        self.assertIsNone(last["next_after"])
        self.assertNotIn("ip.src", json.dumps(first))

    def test_rejects_invalid_queries_and_incomplete_captures(self):
        read = self.reader()
        for kind, query in (("frames", ""), ("timeline", "limit=501"),
                            ("timeline", "after=1&after=2"), ("frames", "second=10&extra=1")):
            with self.assertRaises(ValueError):
                read(self.root, CID, kind, query)
        self.manifest.write_text(json.dumps({"id": CID, "status": "processing", "sha256": "a" * 64}))
        with self.assertRaises(ValueError):
            read(self.root, CID, "timeline", "")
        with self.assertRaises(ValueError):
            read(self.root, "../bad", "timeline", "")


if __name__ == "__main__":
    unittest.main()
