"""Regression checks for safe release metadata and publication gates."""
from __future__ import annotations

import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.validate_release_version import validate  # noqa: E402
WORKFLOWS = (
    ROOT / ".github" / "workflows" / "proposed-ghcr-release.yml",
    ROOT / "OSIRIS-Release-Hardening-01" / "publication" / "proposed-ghcr-workflow.yaml",
)
DIGEST = "sha256:6c905f47039ccead7e05e9c452b9a880e02d5a410d7eb6b70fa71fd9f7f54a36"


class ReleaseVersionTests(unittest.TestCase):
    def test_accepts_stable_and_prerelease_versions(self):
        for value in ("0.0.0", "1.5.5", "2.0.0-rc.2", "1.2.3-beta.1+build.5"):
            if "+" not in value:
                with self.subTest(value=value):
                    validate(value)

    def test_rejects_malformed_or_unsafe_versions(self):
        for value in (
            "", "01.2.3", "1.02.3", "1.2", "v1.2.3", "1.2.3+build.5",
            "1.2.3-01", "1.2.3/other", "1.2.3;echo-bad", "$(id)",
            "1.2.3\nlatest", "a" * 129,
        ):
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate(value)

    def test_publication_requires_exact_tag_match(self):
        with patch.dict(os.environ, {
            "OSIRIS_REQUIRE_TAG_MATCH": "1",
            "GITHUB_REF_TYPE": "tag",
            "GITHUB_REF_NAME": "1.5.5",
        }, clear=False):
            validate("1.5.5")
            with self.assertRaises(ValueError):
                validate("1.5.6")
            os.environ["GITHUB_REF_TYPE"] = "branch"
            with self.assertRaises(ValueError):
                validate("1.5.5")


class WorkflowGuardTests(unittest.TestCase):
    def test_both_workflow_copies_keep_publication_hard_disabled(self):
        for path in WORKFLOWS:
            with self.subTest(path=str(path)):
                text = path.read_text(encoding="utf-8")
                self.assertIn("if: ${{ false &&", text)
                self.assertIn("packages: write", text)
                self.assertIn("default: false", text)
                self.assertEqual(text.count("${{ inputs.version }}"), 2)
                self.assertIn("RELEASE_VERSION: ${{ inputs.version }}", text)
                self.assertNotIn('osiris:${{ inputs.version }}', text)
                self.assertIn(DIGEST, text)
                self.assertNotIn("aquasec/trivy:0.77.0 image", text)

    def test_workflow_version_input_is_not_interpolated_into_shell(self):
        for path in WORKFLOWS:
            with self.subTest(path=str(path)):
                lines = path.read_text(encoding="utf-8").splitlines()
                for index, line in enumerate(lines):
                    if line.strip() == "run: |":
                        run_indent = len(line) - len(line.lstrip())
                        block = []
                        for following in lines[index + 1:]:
                            if following.strip() and len(following) - len(following.lstrip()) <= run_indent:
                                break
                            block.append(following)
                        self.assertFalse(any("${{ inputs.version }}" in item for item in block))


if __name__ == "__main__":
    unittest.main()
