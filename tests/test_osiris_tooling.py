"""Local regression tests for the unified engineering helpers."""
import hashlib
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from osiris_tooling import ValidationError, package_stage, stage_files, validate_source


class ToolingTests(unittest.TestCase):
    def test_source_lock(self):
        self.assertGreater(validate_source(ROOT), 0)

    def test_package_is_repeatable_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            stage = base / "stage"
            stage.mkdir()
            (stage / "RELEASE-STAGING-MANIFEST.json").write_text("{}")
            (stage / "README.md").write_text("synthetic")
            count, digest = package_stage(stage, base / "a.zip")
            self.assertEqual(count, 2)
            self.assertEqual(digest, package_stage(stage, base / "b.zip")[1])
            self.assertEqual(digest, hashlib.sha256((base / "a.zip").read_bytes()).hexdigest())
            with zipfile.ZipFile(base / "a.zip") as archive:
                self.assertIsNone(archive.testzip())
            with self.assertRaises(FileExistsError):
                package_stage(stage, base / "a.zip")
            with self.assertRaises(ValidationError):
                package_stage(stage, stage / "inside.zip")

    def test_rejects_sensitive_staging_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            stage = Path(tmp)
            (stage / "RELEASE-STAGING-MANIFEST.json").write_text("{}")
            for name in (".env", "capture.pcap", "WORKER-test-STATUS.json", "image.zip", "execution.jsonl"):
                path = stage / name
                path.write_text("synthetic")
                with self.subTest(name=name), self.assertRaises(ValidationError):
                    stage_files(stage)
                path.unlink()

    def test_requires_staging_marker(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValidationError):
                stage_files(tmp)


if __name__ == "__main__":
    unittest.main()
