import json
from decimal import Decimal
from collections import Counter

def aggregate_tcp(source, destination):
    streams = {}
    with source.open(encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if not r["tcp.stream"]:
                continue
            key = (r["capture_id"], int(r["tcp.stream"]))
            src = (r["ip.src"] or r["ipv6.src"], r["tcp.srcport"])
            dst = (r["ip.dst"] or r["ipv6.dst"], r["tcp.dstport"])
            a, b = sorted((src, dst))
            t = Decimal(r["frame.time_epoch"])
            s = streams.setdefault(key, {"endpoint_a":a,"endpoint_b":b,"first":t,"last":t,
                "a_to_b_packets":0,"b_to_a_packets":0,"a_to_b_bytes":0,"b_to_a_bytes":0})
            if (a,b) != (s["endpoint_a"],s["endpoint_b"]):
                raise ValueError("Inconsistent TCP stream endpoints")
            direction = "a_to_b" if src == a else "b_to_a"
            s[direction+"_packets"] += 1
            s[direction+"_bytes"] += int(r["frame.len"])
            s["first"] = min(s["first"],t)
            s["last"] = max(s["last"],t)
    temp = destination.with_suffix(".tmp")
    try:
        with temp.open("w",encoding="utf-8") as f:
            for (cid,stream),s in sorted(streams.items()):
                first,last = s.pop("first"),s.pop("last")
                f.write(json.dumps({"capture_id":cid,"tcp_stream":stream,**s,
                    "first_epoch":str(first),"last_epoch":str(last),"observed_seconds":str(last-first)})+"\n")
        temp.replace(destination)
    finally:
        temp.unlink(missing_ok=True)
    return len(streams)
