import json
import tempfile
from pathlib import Path
from processor.temporal import aggregate

with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    source = root / "packets.jsonl"
    dest = root / "seconds.jsonl"
    rows = [("1700000002.000000001", 100, "TCP"),
            ("1700000000.999999999", 42, "ARP"),
            ("1700000000.000000001", 58, "UDP"),
            ("-0.000000001", 60, "TCP")]
    source.write_text("".join(json.dumps({"capture_id":"fixture","frame.time_epoch":t,
        "frame.len":n,"_ws.col.Protocol":p})+"\n" for t,n,p in rows))
    assert aggregate(source,dest)==3
    result=[json.loads(line) for line in dest.read_text().splitlines()]
    assert [r["bucket_epoch"] for r in result]==[-1,1700000000,1700000002]
    b=result[1]
    assert (b["packets"],b["frame_bytes"],b["min_frame_bytes"],b["max_frame_bytes"],b["avg_frame_bytes"])==(2,100,42,58,50)
    assert b["protocols"]=={"ARP":1,"UDP":1}
    assert sum(r["packets"] for r in result)==4
    assert sum(r["frame_bytes"] for r in result)==260
    original=dest.read_bytes()
    aggregate(source,dest)
    assert dest.read_bytes()==original
    source.write_text("")
    assert aggregate(source,dest)==0 and dest.read_bytes()==b""
    print("Temporal assertions passed: boundaries, ordering, sparse gaps, conservation, rebuild, empty input")
