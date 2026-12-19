#!/usr/bin/env python3
"""Install and verify the OSIRIS pinned Alpine package set."""
import json
import os
import subprocess
import sys
from pathlib import Path

LOCK, EPOCH = Path(sys.argv[1]), int(sys.argv[2])
data = json.loads(LOCK.read_text(encoding="utf-8"))
expected_repos = [line.strip() for line in Path("/etc/apk/repositories").read_text().splitlines() if line.strip()]
if expected_repos != data["repositories"]:
    raise SystemExit("APK repository configuration differs from lock")

def installed_db():
    result = {}
    text = Path("/lib/apk/db/installed").read_text(encoding="utf-8")
    for stanza in text.strip().split("\n\n"):
        fields = {}
        for line in stanza.splitlines():
            if len(line) > 2 and line[1] == ":":
                fields.setdefault(line[0], line[2:])
        if "P" in fields:
            result[fields["P"]] = {
                "name": fields["P"], "version": fields.get("V", ""),
                "architecture": fields.get("A", ""),
                "checksum": fields.get("C", "")
            }
    return result

specs = sorted(f'{p["name"]}={p["version"]}' for p in data["installPackages"])
proc = subprocess.run(
    ["apk", "add", "--upgrade", "--no-cache", "--no-interactive", *specs],
    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True
)
if proc.returncode:
    sys.stderr.write(proc.stdout)
    raise SystemExit(proc.returncode)

actual = installed_db()
expected = {p["name"]: {k: p[k] for k in ("name", "version", "architecture", "checksum")}
            for p in data["packages"]}
if actual != expected:
    missing = sorted(set(expected) - set(actual))
    extra = sorted(set(actual) - set(expected))
    changed = sorted(n for n in set(actual) & set(expected) if actual[n] != expected[n])
    raise SystemExit(f"APK lock mismatch missing={missing} extra={extra} changed={changed}")

# apk records a wall-clock progress log by default. It is diagnostic only and
# must never be embedded in the runtime image.
Path("/var/log/apk.log").unlink(missing_ok=True)
cache = Path("/var/cache/apk")
if cache.exists():
    for entry in cache.iterdir():
        if entry.is_dir() and not entry.is_symlink():
            import shutil
            shutil.rmtree(entry)
        else:
            entry.unlink()

print(f"Verified {len(expected)} locked APK records; removed time-varying APK logs and cache")
