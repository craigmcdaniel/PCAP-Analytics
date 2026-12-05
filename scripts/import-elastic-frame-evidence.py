"""Import fixture frame metadata with strict mapping and validate idempotency."""
import hashlib,json,os,sys,urllib.request,urllib.error
from pathlib import Path
INDEX="thoth-pcap-frames-v1"
MAPPING=json.loads("{\"dynamic\":\"strict\",\"properties\":{\"capture_id\":{\"type\":\"keyword\"},\"source_sha256\":{\"type\":\"keyword\"},\"dissector_version\":{\"type\":\"keyword\"},\"frame_number\":{\"type\":\"long\"},\"@timestamp\":{\"type\":\"date_nanos\"},\"frame_epoch\":{\"type\":\"keyword\"},\"frame_bytes\":{\"type\":\"long\"},\"protocol\":{\"type\":\"keyword\"},\"tcp_stream\":{\"type\":\"long\"},\"transaction_bucket_epoch\":{\"type\":\"long\"},\"frame_role\":{\"type\":\"keyword\"},\"method\":{\"type\":\"keyword\"},\"response_code\":{\"type\":\"integer\"},\"request_frame\":{\"type\":\"long\"},\"response_frame\":{\"type\":\"long\"}}}")
MAPPING["properties"]["bucket_epoch"]={"type":"alias","path":"transaction_bucket_epoch"}
ROOT=Path(sys.argv[1])
data=(ROOT/"elastic-frames-v1.ndjson").read_bytes()
assert hashlib.sha256(data).hexdigest()=="65cf53adb74448deee069cab92ad1ad8d929bd3b4eed747b9ea58b604574c07f"
base=os.environ["ES_URL"].rstrip("/")
auth=os.environ["ES_AUTHORIZATION"]
def req(method,path,body=None,ctype="application/json"):
    if isinstance(body,dict): body=json.dumps(body).encode()
    request=urllib.request.Request(base+path,data=body,method=method,headers={"Authorization":auth,"Content-Type":ctype})
    with urllib.request.urlopen(request,timeout=30) as response: return json.load(response)
try:
    existing=req("GET","/"+INDEX)
except urllib.error.HTTPError as error:
    if error.code!=404: raise
    req("PUT","/"+INDEX,{"settings":{"number_of_shards":1,"number_of_replicas":0},"mappings":MAPPING})
    existing=req("GET","/"+INDEX)
assert existing[INDEX]["mappings"]==MAPPING
for run in (1,2):
    bulk=req("POST","/_bulk?refresh=wait_for",data,"application/x-ndjson")
    assert not bulk["errors"]
    created=sum(item["index"]["result"]=="created" for item in bulk["items"])
    assert req("GET","/"+INDEX+"/_count")["count"]==3494
    q={"query":{"bool":{"filter":[{"term":{"capture_id":"fb11ad1c-7bcb-460b-baef-bbbc373afb3c"}},{"term":{"transaction_bucket_epoch":1796463780}}]}}}
    assert req("POST","/"+INDEX+"/_count",q)["count"]==86
    q["query"]["bool"]["filter"][1]={"term":{"bucket_epoch":1796463780}}
    assert req("POST","/"+INDEX+"/_count",q)["count"]==86
    assert run!=2 or created==0
    print(json.dumps({"run":run,"created":created,"total_frames":3494,"selected_bucket_frames":86}))
