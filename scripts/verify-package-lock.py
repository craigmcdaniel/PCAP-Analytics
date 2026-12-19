import json
from pathlib import Path

lock = json.loads(Path("/tmp/lock.json").read_text())
records = {}
for stanza in Path("/lib/apk/db/installed").read_text().strip().split("\n\n"):
    fields = {}
    for line in stanza.splitlines():
        if len(line) > 2 and line[1] == ":":
            fields.setdefault(line[0], line[2:])
    if "P" in fields:
        records[fields["P"]] = {
            "name": fields["P"], "version": fields.get("V", ""),
            "architecture": fields.get("A", ""), "checksum": fields.get("C", "")
        }
expected = {p["name"]: {k: p[k] for k in ("name", "version", "architecture", "checksum")}
            for p in lock["packages"]}
print("LOCK_MATCH", records == expected, "APK_RECORDS", len(records),
      "APK_LOG_ABSENT", not Path("/var/log/apk.log").exists(),
      "INSTALL_HELPER_ABSENT", not Path("/tmp/install-locked-apks.py").exists())
if records != expected or Path("/var/log/apk.log").exists():
    raise SystemExit(1)
