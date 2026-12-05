import json,tempfile
from pathlib import Path
from historical import query
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    (root/"manifests").mkdir()
    (root/"output").mkdir()
    cid="00000000-0000-4000-8000-000000000001"
    (root/"manifests"/(cid+".json")).write_text('{"status":"complete"}')
    p=root/"output"/(cid+".seconds.jsonl")
    p.write_text("".join(json.dumps({"bucket_epoch":t,"packets":n,"protocols":p})+"\n" for t,n,p in [(10,2,{"ARP":2}),(11,3,{"TCP":3}),(12,1,{"UDP":1})]))
    rows=query(root,cid,"seconds",10,12)
    assert [r["bucket_epoch"] for r in rows]==[10,11]
    assert sum(r["packets"] for r in rows)==5
    assert query(root,cid,"seconds",20,21)==[]
    (root/"output"/(cid+".tcp.jsonl")).write_text("")
    assert query(root,cid,"tcp")==[]
    try:
        query(root,"../bad","seconds",0,1)
        raise AssertionError("invalid ID accepted")
    except ValueError:
        pass
    print("DuckDB historical query assertions passed")
