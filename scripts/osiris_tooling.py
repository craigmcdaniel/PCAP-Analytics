"""Shared local-only process, validation and packaging helpers."""
from __future__ import annotations

import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time
import zipfile


class ValidationError(Exception):
    pass


def stamp():
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


class Journal:
    def __init__(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.file = path.open("a", encoding="utf-8")

    def event(self, kind, **fields):
        self.file.write(json.dumps({"time": stamp(), "event": kind, **fields}) + "\n")
        self.file.flush()
        os.fsync(self.file.fileno())

    def close(self):
        self.file.close()


def run_command(args, root, journal):
    journal.event("command_start", argv=list(map(str, args)))
    with subprocess.Popen(list(map(str, args)), cwd=root, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, text=True, errors="replace") as process:
        try:
            for line in process.stdout:
                print(line, end="", flush=True)
                journal.event("output", text=line.rstrip("\r\n"))
        except BaseException:
            process.terminate()
            process.wait()
            raise
        code = process.wait()
    journal.event("command_end", exit_code=code)
    return code


def validate_source(root):
    root = Path(root)
    lock = json.loads((root / "apk-packages.lock.json").read_text(encoding="utf-8-sig"))
    packages = lock.get("packages")
    if not isinstance(packages, list) or not packages:
        raise ValidationError("empty or invalid APK package lock")
    names = set()
    for package in packages:
        if not all(package.get(k) for k in ("name", "version", "architecture", "checksum")):
            raise ValidationError("incomplete APK package record")
        if package["name"] in names:
            raise ValidationError("duplicate APK package name")
        names.add(package["name"])
    for path in (root / "scripts").glob("*.py"):
        ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))
    for path in (root / "tests").glob("*.py"):
        ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))
    return len(packages)


def stage_files(stage):
    stage = Path(stage).resolve()
    if not (stage / "RELEASE-STAGING-MANIFEST.json").is_file():
        raise ValidationError("staging manifest is required")
    files = []
    for path in sorted(stage.rglob("*")):
        rel = path.relative_to(stage)
        if path.is_symlink() or any(p.lower() == ".git" for p in rel.parts):
            raise ValidationError("symlink or Git metadata in staging")
        if not path.is_file():
            continue
        name = path.name.lower()
        if (name.startswith(("worker-", ".env")) and name != ".env.example"
                or path.suffix.lower() in {".pcap", ".pcapng", ".cap", ".zip", ".tar", ".gz", ".png", ".key", ".pem", ".jsonl", ".log"}
                or name.endswith(("-execution.log", "-status.json"))):
            raise ValidationError("excluded file in staging: " + rel.as_posix())
        files.append((path, rel.as_posix()))
    return files


def package_stage(stage, output):
    stage, output = Path(stage).resolve(), Path(output).resolve()
    if output == stage or stage in output.parents:
        raise ValidationError("output must be outside the staging directory")
    files = stage_files(stage)
    output.parent.mkdir(parents=True, exist_ok=True)
    created = False
    try:
        with output.open("xb") as stream:
            created = True
            with zipfile.ZipFile(stream, "w", zipfile.ZIP_DEFLATED) as archive:
                for path, rel in files:
                    info = zipfile.ZipInfo(rel, (1980, 1, 1, 0, 0, 0))
                    info.compress_type = zipfile.ZIP_DEFLATED
                    info.external_attr = 0o100644 << 16
                    archive.writestr(info, path.read_bytes())
        with zipfile.ZipFile(output) as archive:
            if archive.testzip() is not None:
                raise ValidationError("ZIP integrity verification failed")
        return len(files), hashlib.sha256(output.read_bytes()).hexdigest()
    except BaseException:
        if created:
            output.unlink(missing_ok=True)
        raise
