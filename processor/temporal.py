"""Rebuild sparse UTC one-second buckets from normalized packet JSONL."""
import json
from collections import Counter
from decimal import Decimal, ROUND_FLOOR

def aggregate(source, destination):
    buckets = {}
    with source.open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            second = int(Decimal(row["frame.time_epoch"]).to_integral_value(rounding=ROUND_FLOOR))
            size = int(row["frame.len"])
            key = (row["capture_id"], second)
            b = buckets.setdefault(key, {"packets": 0, "frame_bytes": 0,
                "min_frame_bytes": size, "max_frame_bytes": size, "protocols": Counter()})
            b["packets"] += 1
            b["frame_bytes"] += size
            b["min_frame_bytes"] = min(b["min_frame_bytes"], size)
            b["max_frame_bytes"] = max(b["max_frame_bytes"], size)
            b["protocols"][row["_ws.col.Protocol"]] += 1
    temp = destination.with_suffix(".tmp")
    try:
        with temp.open("w", encoding="utf-8") as out:
            for (cid, second), b in sorted(buckets.items()):
                out.write(json.dumps({"capture_id": cid, "bucket_epoch": second,
                    "bucket_seconds": 1, **b,
                    "avg_frame_bytes": b["frame_bytes"] / b["packets"]}) + "\n")
        temp.replace(destination)
    finally:
        temp.unlink(missing_ok=True)
    return len(buckets)
