"""Bounded Grafana views of the same normalized OSIRIS capture artifacts."""
from decimal import Decimal, InvalidOperation, ROUND_FLOOR
import json
import re
from uuid import UUID

from .explorer import read_page


def _manifest(root, cid):
    try:
        canonical = str(UUID(cid))
    except (ValueError, TypeError, AttributeError) as exc:
        raise ValueError("Invalid capture ID") from exc
    if canonical != cid:
        raise ValueError("Invalid capture ID")
    data = json.loads((root / "manifests" / (cid + ".json")).read_text(encoding="utf-8"))
    if data.get("id") != cid or data.get("status") != "complete" or not re.fullmatch(
            r"[0-9a-f]{64}", data.get("sha256", "")):
        raise ValueError("Capture is incomplete or has invalid provenance")
    return data


def _rows(root, cid, suffix):
    with (root / "output" / (cid + suffix)).open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            if row.get("capture_id") != cid:
                raise ValueError("Capture provenance mismatch")
            yield row


def _second(value):
    try:
        stamp = Decimal(str(value))
        if not stamp.is_finite():
            raise ValueError("Invalid timestamp")
        return int(stamp.to_integral_value(rounding=ROUND_FLOOR))
    except InvalidOperation as exc:
        raise ValueError("Invalid timestamp") from exc


def view(root, cid, kind, from_ms, to_ms, point_ms=0):
    if kind not in ("overview", "seconds", "point", "frames", "http"):
        raise ValueError("Unknown view")
    start_ms, end_ms, point_ms = int(from_ms), int(to_ms), int(point_ms)
    if start_ms >= end_ms or max(abs(start_ms), abs(end_ms), abs(point_ms)) > 253402300799999:
        raise ValueError("Invalid time window")
    start, end = start_ms // 1000, -(-end_ms // 1000)
    manifest = _manifest(root, cid)
    if kind == "overview":
        width = max(1, (end - start + 499) // 500)
        bins = {}
        for row in _rows(root, cid, ".seconds.jsonl"):
            second = int(row["bucket_epoch"])
            if not start <= second < end:
                continue
            index = (second - start) // width
            bucket = bins.setdefault(index, {"bucket_epoch": second, "packets": 0, "frame_bytes": 0})
            bucket["bucket_epoch"] = min(bucket["bucket_epoch"], second)
            bucket["packets"] += int(row["packets"])
            bucket["frame_bytes"] += int(row["frame_bytes"])
        return [bins[key] for key in sorted(bins)]
    point = point_ms // 1000
    if not point_ms or not start <= point < end:
        point = next((int(r["bucket_epoch"]) for r in _rows(root, cid, ".seconds.jsonl")
                      if start <= int(r["bucket_epoch"]) < end), None)
    if point is None:
        return []
    if kind == "point":
        return [{"second": point, "point_ms": point * 1000, "source_sha256": manifest["sha256"]}]
    if kind == "seconds":
        result = []
        for row in _rows(root, cid, ".seconds.jsonl"):
            second = int(row["bucket_epoch"])
            if max(start, point - 15) <= second < min(end, point + 16):
                result.append({"bucket_epoch": second, "packets": int(row["packets"]),
                               "frame_bytes": int(row["frame_bytes"])})
        return result
    if kind == "frames":
        return read_page(root, cid, "frames", f"second={point}&limit=500")["items"]
    result = []
    for row in _rows(root, cid, ".http.jsonl"):
        request, response = row.get("request_epoch"), row.get("response_epoch")
        if not any(_second(t) == point for t in (request, response) if t is not None and t != ""):
            continue
        def number(value):
            return int(value) if value not in (None, "") else None
        latency = row.get("observed_latency_seconds")
        result.append({"request_frame": number(row.get("request_frame")),
                       "response_frame": number(row.get("response_frame")),
                       "method": str(row.get("method") or "")[:16],
                       "response_code": number(row.get("response_code")),
                       "latency_seconds": float(Decimal(latency)) if latency not in (None, "") else None})
        if len(result) == 500:
            break
    return result
