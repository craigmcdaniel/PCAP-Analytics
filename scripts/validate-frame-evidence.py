"""Validate local metadata lookup against fixture transaction references."""
import sys
import json
from pathlib import Path
from decimal import Decimal
from time import perf_counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from processor.evidence import resolve_frames, FIELDS

root=Path(r"H:\PCAP-Analytics")
cid="fb11ad1c-7bcb-460b-baef-bbbc373afb3c"
start=perf_counter()
result=resolve_frames(root,cid,[16444,16447])
elapsed=perf_counter()-start
assert result["capture_id"]==cid
assert result["source_sha256"].lower()=="2d349871906555f1f55e75501117a3deb0bd7b4dd18a8690dd704ed4d4fe0711"
req,res=result["frames"]
assert req["frame.number"]=="16444" and res["frame.number"]=="16447"
assert req["http.request.method"]=="POST"
assert res["http.response.code"]=="200"
assert res["http.request_in"]==req["frame.number"]
assert req["tcp.stream"]==res["tcp.stream"]=="0"
latency=(Decimal(res["frame.time_epoch"])-Decimal(req["frame.time_epoch"]))*1000
assert latency==Decimal("12.091")
assert all(set(r)==set(FIELDS) for r in result["frames"])
print(json.dumps({"pair":[16444,16447],"latency_ms":str(latency),"lookup_ms":round(elapsed*1000,2),"metadata_only":True}))
for capture,numbers,error in [(cid,[0],ValueError),(cid,[],ValueError),(cid,[True],ValueError),(cid,list(range(1,66)),ValueError),("invalid",[1],ValueError),(cid,[99999999],LookupError)]:
    try:
        resolve_frames(root,capture,numbers)
    except error:
        continue
    raise AssertionError("Expected rejection")
print("Six negative tests passed")
