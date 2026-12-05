import json, hashlib
from pathlib import Path
from datetime import datetime, timezone
root=Path(r"H:\PCAP-Analytics")
ids=["6702ca44-5fc1-4b83-b3fb-e98f3e7c8ffc","9f2844c8-2bac-44c4-b880-88fb48238c2b","fb11ad1c-7bcb-460b-baef-bbbc373afb3c"]
fields=("bucket_epoch","bucket_seconds","packets","frame_bytes","min_frame_bytes","avg_frame_bytes","max_frame_bytes")
rows=[]
for cid in ids:
    m=json.loads((root/"manifests"/(cid+".json")).read_text(encoding="utf-8"))
    assert m["status"]=="complete"
    batch=[]
    for line in (root/"output"/(cid+".seconds.jsonl")).read_text(encoding="utf-8").splitlines():
        r=json.loads(line)
        assert r["capture_id"]==cid
        doc={k:r[k] for k in fields}
        doc.update(capture_id=cid,source_sha256=m["sha256"])
        doc["@timestamp"]=datetime.fromtimestamp(r["bucket_epoch"],timezone.utc).isoformat()
        key=hashlib.sha256(f'{cid}:{r["bucket_epoch"]}'.encode()).hexdigest()
        batch.append((key,doc))
    assert len(batch)==m["summary"]["bucket_count"]
    assert sum(d["packets"] for _,d in batch)==m["summary"]["packets"]
    assert sum(d["frame_bytes"] for _,d in batch)==m["summary"]["frame_bytes"]
    rows.extend(batch)
assert len(rows)==len({k for k,_ in rows})==235
assert sum(d["packets"] for _,d in rows)==48908
out=root/"elastic-seconds-v1.ndjson"
with out.open("w",encoding="utf-8",newline="\n") as f:
    for key,doc in rows:
        f.write(json.dumps({"index":{"_index":"thoth-pcap-seconds-v1","_id":key}},separators=(",",":"))+"\n")
        f.write(json.dumps(doc,separators=(",",":"))+"\n")
print(json.dumps({"documents":len(rows),"packets":sum(d["packets"] for _,d in rows),"sha256":hashlib.sha256(out.read_bytes()).hexdigest(),"bytes":out.stat().st_size}))
