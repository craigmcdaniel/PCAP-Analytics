import json,tempfile
from pathlib import Path
from processor.conversations import aggregate_tcp
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/"packets.jsonl"
    q=Path(tmp)/"tcp.jsonl"
    rows=[]
    for stream,src,dst,sp,dp,t,n in [("0","192.0.2.1","192.0.2.2","1234","80","2.1",100),("0","192.0.2.2","192.0.2.1","80","1234","1.1",60),("1","192.0.2.1","192.0.2.2","1234","80","3",42),("","192.0.2.1","192.0.2.2","","","4",42)]:
        rows.append({"capture_id":"fixture","tcp.stream":stream,"ip.src":src,"ip.dst":dst,"ipv6.src":"","ipv6.dst":"","tcp.srcport":sp,"tcp.dstport":dp,"frame.time_epoch":t,"frame.len":n})
    p.write_text("".join(json.dumps(r)+"\n" for r in rows))
    assert aggregate_tcp(p,q)==2
    a,b=map(json.loads,q.read_text().splitlines())
    assert a["a_to_b_bytes"]==100 and a["b_to_a_bytes"]==60
    assert a["a_to_b_packets"]==a["b_to_a_packets"]==1
    assert a["first_epoch"]=="1.1" and a["observed_seconds"]=="1.0"
    assert b["a_to_b_bytes"]==42
    old=q.read_bytes()
    aggregate_tcp(p,q)
    assert q.read_bytes()==old
    print("TCP conversation assertions passed")
