"""Bounded, read-only views of normalized capture metadata."""
from decimal import Decimal, InvalidOperation, ROUND_FLOOR
import json
import re
from urllib.parse import parse_qs
from uuid import UUID


def read_page(root, cid, kind, query=""):
    try:
        canonical = str(UUID(cid))
    except (ValueError, TypeError, AttributeError) as exc:
        raise ValueError("Invalid capture ID") from exc
    if canonical != cid or kind not in ("timeline", "frames"):
        raise ValueError("Invalid capture or view")
    args = parse_qs(query, keep_blank_values=True, strict_parsing=True, max_num_fields=3)
    allowed = {"after", "limit"} | ({"second"} if kind == "frames" else set())
    if set(args) - allowed or any(len(v) != 1 or not re.fullmatch(r"-?[0-9]{1,12}", v[0])
                                 for v in args.values()):
        raise ValueError("Invalid query")
    limit = int(args.get("limit", ["200"])[0])
    after = int(args["after"][0]) if "after" in args else None
    if not 1 <= limit <= 500 or (kind == "frames" and after is not None and after < 0):
        raise ValueError("Invalid page")
    if kind == "frames" and "second" not in args:
        raise ValueError("A UTC second is required")
    second = int(args["second"][0]) if kind == "frames" else None
    manifest = json.loads((root / "manifests" / (cid + ".json")).read_text(encoding="utf-8"))
    checksum = manifest.get("sha256", "")
    if manifest.get("id") != cid or manifest.get("status") != "complete" or not re.fullmatch(r"[0-9a-f]{64}", checksum):
        raise ValueError("Capture is incomplete or has invalid provenance")
    suffix = ".seconds.jsonl" if kind == "timeline" else ".jsonl"
    items, previous, more = [], None, False
    with (root / "output" / (cid + suffix)).open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            if row["capture_id"] != cid:
                raise ValueError("Capture provenance mismatch")
            if kind == "timeline":
                key = int(row["bucket_epoch"])
                item = {"bucket_epoch": key, "packets": int(row["packets"]),
                        "frame_bytes": int(row["frame_bytes"])}
            else:
                key = int(row["frame.number"])
                try:
                    epoch = Decimal(row["frame.time_epoch"])
                    if not epoch.is_finite():
                        raise ValueError("Invalid frame timestamp")
                    bucket = int(epoch.to_integral_value(rounding=ROUND_FLOOR))
                except InvalidOperation as exc:
                    raise ValueError("Invalid frame timestamp") from exc
                item = {"frame": key, "epoch": str(row["frame.time_epoch"]),
                        "length": int(row["frame.len"]), "protocol": str(row["_ws.col.Protocol"])[:64]}
            if previous is not None and key <= previous:
                raise ValueError("Normalized records are out of order")
            previous = key
            if (after is not None and key <= after) or (kind == "frames" and bucket != second):
                continue
            if len(items) == limit:
                more = True
                break
            items.append(item)
    cursor_key = "bucket_epoch" if kind == "timeline" else "frame"
    return {"capture_id": cid, "source_sha256": checksum, "kind": kind, "second": second,
            "items": items, "next_after": items[-1][cursor_key] if more else None}
