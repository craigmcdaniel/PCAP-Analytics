import csv
import json
import subprocess
from collections import Counter
from decimal import Decimal
from .config import ROOT
from .temporal import aggregate
from .conversations import aggregate_tcp
from .http_transactions import correlate

FIELDS = ("frame.number","frame.time_epoch","frame.len","ip.src","ip.dst",
          "ipv6.src","ipv6.dst","tcp.srcport","tcp.dstport","udp.srcport",
          "udp.dstport","_ws.col.Protocol","tcp.stream","http.request.method",
          "http.response.code","http.request_in","http.response_in","http.time")

def process(cid):
    source = ROOT / "captures" / "incoming" / (cid + ".pcap")
    output = ROOT / "output" / (cid + ".jsonl")
    temp = output.with_suffix(".tmp")
    raw = output.with_suffix(".tsv.tmp")
    command = ["tshark","-n","-2","-r",str(source),"-d","tcp.port==32168,http","-T","fields","-E","occurrence=f"]
    for field in FIELDS:
        command.extend(["-e",field])
    counts = Counter()
    total = packets = 0
    first = last = None
    try:
        with raw.open("w", encoding="utf-8") as stream:
            subprocess.run(command, stdout=stream, stderr=subprocess.DEVNULL,
                           check=True, timeout=120)
        with raw.open(encoding="utf-8") as stream, temp.open("w",encoding="utf-8") as out:
            for values in csv.reader(stream, delimiter="\t", quoting=csv.QUOTE_NONE):
                if len(values) != len(FIELDS):
                    raise ValueError("Unexpected field count")
                row = dict(zip(FIELDS,values))
                stamp = Decimal(row["frame.time_epoch"])
                first = stamp if first is None else min(first,stamp)
                last = stamp if last is None else max(last,stamp)
                packets += 1
                total += int(row["frame.len"])
                counts[row["_ws.col.Protocol"]] += 1
                out.write(json.dumps({"capture_id":cid, **row})+"\n")
        temp.replace(output)
        bucket_count = aggregate(output, output.with_suffix('.seconds.jsonl'))
        tcp_count = aggregate_tcp(output, output.with_suffix('.tcp.jsonl'))
        http_counts = correlate(output, output.with_suffix(".http.jsonl"))
        return {"http_transactions":http_counts,"tcp_stream_count":tcp_count,"bucket_count":bucket_count,"packets":packets,"frame_bytes":total,"protocols":dict(counts),
                "first_epoch":str(first) if first is not None else None,
                "last_epoch":str(last) if last is not None else None}
    finally:
        raw.unlink(missing_ok=True)
        temp.unlink(missing_ok=True)
