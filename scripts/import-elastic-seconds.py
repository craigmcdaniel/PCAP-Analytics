#!/usr/bin/env python3
"""Import the validated temporal fixture export using a local ES endpoint."""
import os, json, hashlib, urllib.request, urllib.error, base64, sys
from pathlib import Path
data=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(data).hexdigest()=="02d2d155e9856f5668fa88f33c9eccd79a42327e9b53cba423a0ceb1773eeb61"
index="thoth-pcap-seconds-v1"
lines=data.splitlines()
assert len(lines)==470
docs=[json.loads(x) for x in lines[1::2]]
assert sum(d["packets"] for d in docs)==48908
auth=os.environ["ES_AUTHORIZATION"]
base=os.environ.get("ES_URL","http://127.0.0.1:9200").rstrip("/")
def request(method,path,body=None,ctype="application/json"):
    if isinstance(body,dict): body=json.dumps(body).encode()
    req=urllib.request.Request(base+path,data=body,method=method,headers={"Authorization":auth,"Content-Type":ctype})
    with urllib.request.urlopen(req,timeout=30) as r:
        return json.load(r)
mapping={"dynamic":"strict","properties":{
    "@timestamp":{"type":"date"},"capture_id":{"type":"keyword"},
    "source_sha256":{"type":"keyword"},"bucket_epoch":{"type":"long"},
    "bucket_seconds":{"type":"integer"},"packets":{"type":"long"},
    "frame_bytes":{"type":"long"},"min_frame_bytes":{"type":"long"},
    "max_frame_bytes":{"type":"long"},"avg_frame_bytes":{"type":"double"}}}
try:
    current=request("GET","/"+index)
except urllib.error.HTTPError as e:
    if e.code!=404: raise
    request("PUT","/"+index,{"settings":{"number_of_shards":1,"number_of_replicas":0},"mappings":mapping})
    current=request("GET","/"+index)
assert current[index]["mappings"]==mapping,"Unexpected index mapping"
for run in (1,2):
    response=request("POST","/_bulk?refresh=wait_for",data,"application/x-ndjson")
    assert not response["errors"],"Bulk item failures"
    results=request("POST","/"+index+"/_search",{"size":0,"track_total_hits":True,"aggs":{"packets":{"sum":{"field":"packets"}},"frame_bytes":{"sum":{"field":"frame_bytes"}},"captures":{"terms":{"field":"capture_id","size":10},"aggs":{"packets":{"sum":{"field":"packets"}}}}}})
    assert results["hits"]["total"]["value"]==235
    assert results["aggregations"]["packets"]["value"]==48908
    assert results["aggregations"]["frame_bytes"]["value"]==sum(d["frame_bytes"] for d in docs)
    print(json.dumps({"run":run,"created":sum(x["index"]["result"]=="created" for x in response["items"]),"updated":sum(x["index"]["result"]=="updated" for x in response["items"]),"documents":235,"aggregations":results["aggregations"]}))
