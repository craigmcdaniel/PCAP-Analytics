import json
from decimal import Decimal

def correlate(source, destination):
    requests, responses = {}, []
    with source.open(encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if r["http.request.method"]:
                requests[(r["capture_id"],r["tcp.stream"],r["frame.number"])] = r
            if r["http.response.code"]:
                responses.append(r)
    matched = set()
    counts = {"matched":0,"unmatched_response":0,"unmatched_request":0}
    temp = destination.with_suffix(".tmp")
    def emit(f, req, res, status):
        counts[status] += 1
        r = req or res
        latency = None
        if req and res:
            latency = str(Decimal(res["frame.time_epoch"])-Decimal(req["frame.time_epoch"]))
        f.write(json.dumps({"capture_id":r["capture_id"],"tcp_stream":r["tcp.stream"],
            "status":status,"request_frame":req["frame.number"] if req else None,
            "response_frame":res["frame.number"] if res else None,
            "request_epoch":req["frame.time_epoch"] if req else None,
            "response_epoch":res["frame.time_epoch"] if res else None,
            "method":req["http.request.method"] if req else None,
            "response_code":res["http.response.code"] if res else None,
            "observed_latency_seconds":latency,
            "tshark_http_time":res["http.time"] if res else None})+"\n")
    try:
        with temp.open("w",encoding="utf-8") as f:
            for res in responses:
                key=(res["capture_id"],res["tcp.stream"],res["http.request_in"])
                req=requests.get(key) if res["tcp.stream"] and res["http.request_in"] else None
                if req:
                    matched.add(key)
                emit(f,req,res,"matched" if req else "unmatched_response")
            for key,req in requests.items():
                if key not in matched:
                    emit(f,req,None,"unmatched_request")
        temp.replace(destination)
    finally:
        temp.unlink(missing_ok=True)
    return counts
