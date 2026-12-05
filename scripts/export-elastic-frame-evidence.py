"""Export only allowlisted frame metadata referenced by the validated HTTP fixtures."""
import hashlib
import json
from collections import Counter
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

ROOT = Path(r"H:\PCAP-Analytics")
INDEX = "thoth-pcap-frames-v1"
IDS = ("6702ca44-5fc1-4b83-b3fb-e98f3e7c8ffc",
       "9f2844c8-2bac-44c4-b880-88fb48238c2b",
       "fb11ad1c-7bcb-460b-baef-bbbc373afb3c")
def stamp(value):
    epoch = Decimal(value)
    whole = int(epoch)
    return datetime.fromtimestamp(whole, timezone.utc).strftime("%Y-%m-%dT%H:%M:%S") + f".{int((epoch-whole)*10**9):09d}Z"

def build(root):
    rows = []
    for cid in IDS:
        m = json.loads((root / "manifests" / f"{cid}.json").read_text())
        assert m["id"] == cid and m["status"] == "complete"
        wanted = {}
        for line in (root / "output" / f"{cid}.http.jsonl").read_text().splitlines():
            t = json.loads(line)
            assert t["capture_id"] == cid
            # Use the transaction's request-time bucket, including for its response frame.
            epoch = int(Decimal(t["request_epoch"] or t["response_epoch"]))
            for role in ("request", "response"):
                number = t[role+"_frame"]
                if number:
                    wanted.setdefault(int(number), set()).add((role, epoch))
        found = set()
        with (root / "output" / f"{cid}.jsonl").open(encoding="utf-8") as source:
            for line in source:
                r = json.loads(line)
                n = int(r["frame.number"])
                if n not in wanted:
                    continue
                assert r["capture_id"] == cid and n not in found
                found.add(n)
                doc = {"capture_id":cid,"source_sha256":m["sha256"],
                       "dissector_version":"4.6.9","frame_number":n,
                       "@timestamp":stamp(r["frame.time_epoch"]),
                       "frame_epoch":r["frame.time_epoch"],
                       "frame_bytes":int(r["frame.len"]),
                       "protocol":r["_ws.col.Protocol"],
                       "tcp_stream":int(r["tcp.stream"]),
                       "transaction_bucket_epoch":sorted({b for _,b in wanted[n]}),
                       "frame_role":sorted({role for role,_ in wanted[n]}),
                       "method":r["http.request.method"] or None,
                       "response_code":int(r["http.response.code"]) if r["http.response.code"] else None,
                       "request_frame":int(r["http.request_in"]) if r["http.request_in"] else None,
                       "response_frame":int(r["http.response_in"]) if r["http.response_in"] else None}
                key = hashlib.sha256(f"{cid}:{n}".encode()).hexdigest()
                rows.append((key,doc))
        assert found == wanted.keys()
    assert len(rows) == len({k for k,_ in rows})
    return rows

def main():
    rows = build(ROOT)
    counts = Counter(d["capture_id"] for _,d in rows)
    cid = IDS[2]
    subset = {d["frame_number"]:d for _,d in rows if d["capture_id"]==cid}
    req,res = subset[16444],subset[16447]
    assert res["request_frame"] == 16444
    assert (Decimal(res["frame_epoch"])-Decimal(req["frame_epoch"]))*1000 == Decimal("12.091")
    assert len([d for d in subset.values() if 1796463780 in d["transaction_bucket_epoch"]]) == 86
    target=ROOT/"elastic-frames-v1.ndjson"
    temp=target.with_suffix(".tmp")
    with temp.open("w",encoding="utf-8",newline="\n") as f:
        for key,doc in rows:
            f.write(json.dumps({"index":{"_index":INDEX,"_id":key}})+"\n")
            f.write(json.dumps(doc)+"\n")
    temp.replace(target)
    print(json.dumps({"documents":len(rows),"per_capture":counts,"selected_bucket_frames":86,
                      "bytes":target.stat().st_size,"sha256":hashlib.sha256(target.read_bytes()).hexdigest()}))
if __name__=="__main__":
    main()
