#!/usr/bin/env python3
"""OSIRIS local engineering entry point. No publishing or service management."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys
import subprocess

from osiris_tooling import Journal, ValidationError, package_stage, run_command, stage_files, validate_source

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--log", type=Path, default=ROOT / "qualification" / "osiris-cli-execution.jsonl")
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build", help="build one local candidate")
    build.add_argument("--tag", required=True)
    build.add_argument("--version", default="0.1.0-dev-rh02")
    build.add_argument("--allow-dirty", action="store_true")
    build.add_argument("--repeat", action="store_true", help="build two candidates using tag as prefix")
    build.add_argument("--results", type=Path, help="paired-build results path")
    test = sub.add_parser("test", help="run the existing isolated Docker regression suite")
    test.add_argument("--processor-image", required=True)
    test.add_argument("--historical-image", required=True)
    test.add_argument("--results", type=Path)
    sub.add_parser("validate", help="check source syntax and locked package records")
    audit = sub.add_parser("audit", help="check source and optionally review staging exclusions")
    audit.add_argument("--stage", type=Path)
    package = sub.add_parser("package", help="archive a curated review staging directory")
    package.add_argument("--stage", type=Path, required=True)
    package.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    journal = Journal(args.log)
    journal.event("task_start", command=args.command)
    code = 1
    try:
        if args.command == "build":
            if args.repeat:
                if not args.results or args.results.exists():
                    raise ValidationError("--repeat requires a new --results path")
                if not args.allow_dirty and subprocess.check_output(
                        ["git", "status", "--porcelain", "--untracked-files=all"], cwd=ROOT):
                    raise ValidationError("working tree is dirty; use --allow-dirty for local experiments")
                cmd = ["powershell.exe", "-NoProfile", "-NonInteractive", "-File",
                       str(ROOT / "scripts/build-deterministic-candidates.ps1"),
                       "-TagPrefix", args.tag, "-Version", args.version]
                if args.results:
                    cmd += ["-ResultsPath", str(args.results.resolve())]
            else:
                if args.results:
                    raise ValidationError("--results requires --repeat")
                cmd = ["powershell.exe", "-NoProfile", "-NonInteractive", "-File",
                       str(ROOT / "scripts/build-candidate.ps1"), "-Tag", args.tag, "-Version", args.version]
                if args.allow_dirty:
                    cmd.append("-AllowDirty")
            code = 0 if run_command(cmd, ROOT, journal) == 0 else 1
        elif args.command == "test":
            if args.results and args.results.exists():
                raise ValidationError("test results path already exists")
            cmd = ["powershell.exe", "-NoProfile", "-NonInteractive", "-File",
                   str(ROOT / "scripts/test-all.ps1"), "-ProcessorImage", args.processor_image,
                   "-HistoricalImage", args.historical_image]
            if args.results:
                cmd += ["-ResultsPath", str(args.results.resolve())]
            code = 0 if run_command(cmd, ROOT, journal) == 0 else 1
        elif args.command in ("validate", "audit"):
            count = validate_source(ROOT)
            print(f"Source syntax and {count} APK records validated", flush=True)
            journal.event("source_validated", package_count=count)
            if args.command == "audit" and args.stage:
                files = stage_files(args.stage)
                print(f"Staging exclusion checks passed: {len(files)} files", flush=True)
                journal.event("stage_checked", file_count=len(files))
            code = 0
        else:
            count, digest = package_stage(args.stage, args.output)
            print(f"Packaged {count} files; SHA256 {digest}", flush=True)
            journal.event("package_created", file_count=count, sha256=digest)
            code = 0
    except (ValidationError, ValueError, FileNotFoundError, FileExistsError) as exc:
        print(f"Validation error: {exc}", file=sys.stderr)
        journal.event("validation_error", error=str(exc))
        code = 3
    except (OSError, subprocess.CalledProcessError, KeyboardInterrupt) as exc:
        print(f"Execution error: {exc}", file=sys.stderr)
        journal.event("execution_error", error=str(exc))
        code = 1
    finally:
        journal.event("task_end", exit_code=code)
        journal.close()
    return code


if __name__ == "__main__":
    raise SystemExit(main())
