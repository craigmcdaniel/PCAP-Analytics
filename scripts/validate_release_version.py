#!/usr/bin/env python3
"""Validate owner-supplied release versions as safe SemVer/Docker tags."""
from __future__ import annotations

import os
import re
import sys

# SemVer core plus prerelease identifiers. Build metadata is deliberately
# excluded because Docker/OCI tags do not permit '+'. This is ASCII-only.
_VERSION = re.compile(
    r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
    r"(?:-((?:0|[1-9][0-9]*|[0-9]*[A-Za-z-][0-9A-Za-z-]*)"
    r"(?:\.(?:0|[1-9][0-9]*|[0-9]*[A-Za-z-][0-9A-Za-z-]*))*))?\Z",
    re.ASCII,
)


def validate(version: str) -> None:
    if not version or len(version) > 128 or not _VERSION.fullmatch(version):
        raise ValueError("version must be a Docker-safe SemVer X.Y.Z, optionally with a valid prerelease")
    if os.environ.get("OSIRIS_REQUIRE_TAG_MATCH") == "1":
        if os.environ.get("GITHUB_REF_TYPE") != "tag":
            raise ValueError("publication requires a Git tag ref")
        if os.environ.get("GITHUB_REF_NAME") != version:
            raise ValueError("release version must exactly match the Git tag")


if __name__ == "__main__":
    try:
        value = os.environ.get("RELEASE_VERSION", "")
        validate(value)
        print(f"Validated release version: {value}")
    except ValueError as error:
        print(f"Invalid release version: {error}", file=sys.stderr)
        raise SystemExit(2)
