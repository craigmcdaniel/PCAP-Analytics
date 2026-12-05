import json,tempfile
from pathlib import Path
from processor.http_transactions import correlate
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/"packets.jsonl"
    q=Path(tmp)/"http.jsonl"
    rows=[]
    for frame,stream,t,method,code,ref in [("1","0","10.1","POST","",""),("2","0","10.125","","200","1"),("3","1","11","GET","",""),("4","2","12","","200","1")]:
        rows.append({"capture_id":"fixture","frame.number":frame,"tcp.stream":stream,"frame.time_epoch":t,"http.request.method":method,"http.response.code":code,"http.request_in":ref,"http.time":"0.025" if frame=="2" else ""})
    p.write_text("".join(json.dumps(r)+"\n" for r in rows))
    assert correlate(p,q)=={"matched":1,"unmatched_response":1,"unmatched_request":1}
    a,b,c=map(json.loads,q.read_text().splitlines())
    assert a["observed_latency_seconds"]=="0.025" and a["method"]=="POST"
    assert b["request_frame"] is None and c["response_frame"] is None
    print("HTTP correlation assertions passed")
