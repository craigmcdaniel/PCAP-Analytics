import os,json,hashlib,urllib.request,urllib.error,sys
from pathlib import Path
root=Path(sys.argv[1])
base=os.environ["ES_URL"].rstrip("/")
auth=os.environ["ES_AUTHORIZATION"]
def req(method,path,body=None,ctype="application/json"):
    if isinstance(body,dict): body=json.dumps(body).encode()
    q=urllib.request.Request(base+path,data=body,method=method,headers={"Authorization":auth,"Content-Type":ctype})
    with urllib.request.urlopen(q,timeout=30) as r: return json.load(r)
common={"capture_id":"keyword","source_sha256":"keyword","dissector_version":"keyword","tcp_stream":"long","@timestamp":"date_nanos"}
schemas={"tcp":{**common,"end_timestamp":"date_nanos","observed_seconds":"double",**{k:"long" for k in ("a_to_b_packets","b_to_a_packets","a_to_b_bytes","b_to_a_bytes")}},"http":{**common,"bucket_epoch":"long","status":"keyword","method":"keyword","request_frame":"long","response_frame":"long","response_code":"integer","request_timestamp":"date_nanos","response_timestamp":"date_nanos","latency_ms":"double","native_parity_exception":"boolean"}}
expected={"tcp":(3,"9d4b9c8d51d165ca58508f7c74338ca63c2f376821db820ef9a436ddac351342"),"http":(1747,"a4ef3b7a7cad47893a37755b78f80a67a0e47e0e884fa5405b96fe1f87527ec2")}
for kind,(count,digest) in expected.items():
    index=f"thoth-pcap-{kind}-v1"
    data=(root/f"elastic-{kind}-v1.ndjson").read_bytes()
    assert hashlib.sha256(data).hexdigest()==digest
    mapping={"dynamic":"strict","properties":{k:{"type":v} for k,v in schemas[kind].items()}}
    try: existing=req("GET","/"+index)
    except urllib.error.HTTPError as e:
        if e.code!=404: raise
        req("PUT","/"+index,{"settings":{"number_of_shards":1,"number_of_replicas":0},"mappings":mapping})
        existing=req("GET","/"+index)
    assert existing[index]["mappings"]==mapping
    aggs={"captures":{"terms":{"field":"capture_id","size":10}}}
    if kind=="tcp":
        aggs.update({k:{"sum":{"field":k}} for k in ("a_to_b_packets","b_to_a_packets","a_to_b_bytes","b_to_a_bytes")})
    else:
        aggs.update({"statuses":{"terms":{"field":"status"}},"exceptions":{"filter":{"term":{"native_parity_exception":True}}},"latency":{"avg":{"field":"latency_ms"}}})
    for run in (1,2):
        r=req("POST","/_bulk?refresh=wait_for",data,"application/x-ndjson")
        assert not r["errors"]
        result=req("POST","/"+index+"/_search",{"size":0,"track_total_hits":True,"aggs":aggs})
        assert result["hits"]["total"]["value"]==count
        a=result["aggregations"]
        if kind=="tcp":
            assert a["a_to_b_packets"]["value"]+a["b_to_a_packets"]["value"]==48908
            assert a["a_to_b_bytes"]["value"]+a["b_to_a_bytes"]["value"]==47420189
        else:
            assert a["exceptions"]["doc_count"]==1
            for epoch,expected_count in ((1796463780,43),(1796463782,35)):
                q={"query":{"bool":{"filter":[{"term":{"capture_id":"fb11ad1c-7bcb-460b-baef-bbbc373afb3c"}},{"term":{"bucket_epoch":epoch}}]}}}
                assert req("POST","/"+index+"/_count",q)["count"]==expected_count
            assert req("POST","/"+index+"/_count",{"query":{"exists":{"field":"bucket_epoch"}}})["count"]==1747
            assert a["statuses"]["buckets"]==[{"key":"matched","doc_count":1747}]
        created=sum(x["index"]["result"]=="created" for x in r["items"])
        assert run!=2 or created==0
        print(json.dumps({"index":index,"run":run,"created":created,"documents":count,"aggregations":a}))
