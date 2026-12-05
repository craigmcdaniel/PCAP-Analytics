import json, hashlib
from pathlib import Path
from decimal import Decimal
from datetime import datetime, timezone
from collections import Counter
root=Path(r"H:\PCAP-Analytics")
ids=["6702ca44-5fc1-4b83-b3fb-e98f3e7c8ffc","9f2844c8-2bac-44c4-b880-88fb48238c2b","fb11ad1c-7bcb-460b-baef-bbbc373afb3c"]
def stamp(s):
    t=Decimal(s); whole=int(t)
    return datetime.fromtimestamp(whole,timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")+f".{int((t-whole)*10**9):09d}Z"
def emit(out,index,key,doc):
    out.append((hashlib.sha256(key.encode()).hexdigest(),doc))
outputs={"tcp":[],"http":[]}
for cid in ids:
    m=json.loads((root/"manifests"/(cid+".json")).read_text())
    assert m["status"]=="complete"
    provenance={"capture_id":cid,"source_sha256":m["sha256"],"dissector_version":"4.6.9"}
    tcp=[json.loads(x) for x in (root/"output"/(cid+".tcp.jsonl")).read_text().splitlines()]
    assert len(tcp)==m["summary"]["tcp_stream_count"]
    assert sum(r["a_to_b_packets"]+r["b_to_a_packets"] for r in tcp)==m["summary"]["packets"]
    assert sum(r["a_to_b_bytes"]+r["b_to_a_bytes"] for r in tcp)==m["summary"]["frame_bytes"]
    for r in tcp:
        assert r["capture_id"]==cid
        d={**provenance,"tcp_stream":int(r["tcp_stream"]),"@timestamp":stamp(r["first_epoch"]),"end_timestamp":stamp(r["last_epoch"]),"observed_seconds":float(r["observed_seconds"])}
        for k in ("a_to_b_packets","b_to_a_packets","a_to_b_bytes","b_to_a_bytes"): d[k]=r[k]
        emit(outputs["tcp"],"tcp",f'{cid}:{d["tcp_stream"]}',d)
    http=[json.loads(x) for x in (root/"output"/(cid+".http.jsonl")).read_text().splitlines()]
    counts=Counter(r["status"] for r in http)
    assert all(counts[k]==v for k,v in m["summary"]["http_transactions"].items())
    for r in http:
        assert r["capture_id"]==cid
        d={**provenance,"tcp_stream":int(r["tcp_stream"]),"status":r["status"],"@timestamp":stamp(r["request_epoch"] or r["response_epoch"]),"method":r["method"]}
        for k in ("request_frame","response_frame","response_code"): d[k]=int(r[k]) if r[k] else None
        for k in ("request","response"): d[k+"_timestamp"]=stamp(r[k+"_epoch"]) if r[k+"_epoch"] else None
        d["latency_ms"]=float(Decimal(r["observed_latency_seconds"])*1000) if r["observed_latency_seconds"] else None
        d["bucket_epoch"]=int(Decimal(r["request_epoch"] or r["response_epoch"]))
        d["native_parity_exception"]=cid==ids[2] and d["response_frame"]==4736
        emit(outputs["http"],"http",f'{cid}:{d["tcp_stream"]}:{d["request_frame"]}:{d["response_frame"]}',d)
for kind,rows in outputs.items():
    assert len(rows)==len({k for k,_ in rows})=={"tcp":3,"http":1747}[kind]
    path=root/f"elastic-{kind}-v1.ndjson"
    with path.open("w",encoding="utf-8",newline="\n") as f:
        for key,doc in rows:
            f.write(json.dumps({"index":{"_index":f"thoth-pcap-{kind}-v1","_id":key}})+"\n")
            f.write(json.dumps(doc)+"\n")
    print(json.dumps({"dataset":kind,"documents":len(rows),"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"bytes":path.stat().st_size}))
