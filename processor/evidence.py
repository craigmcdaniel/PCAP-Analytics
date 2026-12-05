"""Read-only lookup of normalized frame metadata; no payload access."""
import json
import uuid
from pathlib import Path

FIELDS = ("frame.number", "frame.time_epoch", "frame.len",
          "_ws.col.Protocol", "tcp.stream", "http.request.method",
          "http.response.code", "http.request_in", "http.response_in",
          "http.time")

def resolve_frames(root, capture_id, frame_numbers):
    root = Path(root)
    cid = str(uuid.UUID(capture_id))
    wanted = set(frame_numbers)
    if not wanted or len(wanted) > 64 or any(type(n) is not int or n < 1 for n in wanted):
        raise ValueError("Expected 1-64 positive integer frame numbers")
    manifest = json.loads((root / "manifests" / (cid + ".json")).read_text(encoding="utf-8"))
    if manifest["id"] != cid or manifest["status"] != "complete":
        raise ValueError("Capture not complete")
    found = {}
    with (root / "output" / (cid + ".jsonl")).open(encoding="utf-8") as source:
        for line in source:
            row = json.loads(line)
            n = int(row["frame.number"])
            if n not in wanted:
                continue
            if row["capture_id"] != cid or n in found:
                raise ValueError("Frame provenance mismatch")
            found[n] = {k: row[k] for k in FIELDS}
    if wanted != found.keys():
        raise LookupError("Requested frame missing")
    return {"capture_id": cid, "source_sha256": manifest["sha256"],
            "evidence_type": "normalized_frame_metadata",
            "frames": [found[n] for n in sorted(wanted)]}
