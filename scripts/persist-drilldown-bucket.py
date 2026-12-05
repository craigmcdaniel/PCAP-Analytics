from pathlib import Path
import hashlib, subprocess, sys, json
from collections import Counter
root=Path(__file__).resolve().parent
export=root/"export-elastic-drilldown.py"
importer=root/"import-elastic-drilldown.py"
def replace_once(s,old,new):
    if new in s: return s
    assert s.count(old)==1,old
    return s.replace(old,new)
s=export.read_text()
s=replace_once(s,'        d["native_parity_exception"]=', '        d["bucket_epoch"]=int(Decimal(r["request_epoch"] or r["response_epoch"]))\n        d["native_parity_exception"]=')
export.write_text(s,encoding="utf-8")
subprocess.run([sys.executable,str(export)],check=True)
path=Path(r"H:\PCAP-Analytics\elastic-http-v1.ndjson")
lines=path.read_text().splitlines()
counts=Counter((d["capture_id"],d["bucket_epoch"]) for d in map(json.loads,lines[1::2]))
cid="fb11ad1c-7bcb-460b-baef-bbbc373afb3c"
assert counts[cid,1796463780]==43
assert counts[cid,1796463782]==35
digest=hashlib.sha256(path.read_bytes()).hexdigest()
s=importer.read_text()
s=replace_once(s,'"http":{**common,"status"', '"http":{**common,"bucket_epoch":"long","status"')
old="5b53b083cf7d71174c04997fe53a6599fc9b0703f96602a7b9a14f1ab1d8d788"
s=replace_once(s,old,digest)
s=replace_once(s,'            assert a["exceptions"]["doc_count"]==1','            assert a["exceptions"]["doc_count"]==1\n            for epoch,expected_count in ((1796463780,43),(1796463782,35)):\n                q={"query":{"bool":{"filter":[{"term":{"capture_id":"fb11ad1c-7bcb-460b-baef-bbbc373afb3c"}},{"term":{"bucket_epoch":epoch}}]}}}\n                assert req("POST","/"+index+"/_count",q)["count"]==expected_count\n            assert req("POST","/"+index+"/_count",{"query":{"exists":{"field":"bucket_epoch"}}})["count"]==1747')
importer.write_text(s,encoding="utf-8")
print("Verified local bucket counts: 43 and 35; HTTP SHA256:",digest)
