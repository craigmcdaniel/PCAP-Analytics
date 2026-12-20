import struct, pathlib, urllib.request, json, time, hashlib

# This smoke test uploads to a running service. Run it explicitly.
if __name__ != "__main__":
    import unittest
    raise unittest.SkipTest("Live API smoke test must be run explicitly")
root=pathlib.Path("/data")
arp=bytes.fromhex("ffffffffffff02000000000108060001080006040001020000000001c0000201000000000000c0000202")
udp=bytes.fromhex("02000000000202000000000108004500001c0001000040110000c0000201c00002023039303a00080000")
capture=struct.pack("<IHHIIII",0xa1b2c3d4,2,4,0,0,65535,1)
for i,frame in enumerate((arp,udp,arp)):
    capture+=struct.pack("<IIII",1700000000+i,123456,len(frame),len(frame))+frame
base="http://127.0.0.1:9190"
def get(path):
    with urllib.request.urlopen(base+path,timeout=5) as r:
        return json.load(r)
for _ in range(30):
    try:
        get("/health")
        break
    except OSError:
        time.sleep(.2)
else:
    raise RuntimeError("Health timeout")
req=urllib.request.Request(base+"/captures",data=capture,headers={"Content-Type":"application/octet-stream"})
with urllib.request.urlopen(req,timeout=10) as r:
    assert r.status==202
    cid=json.load(r)["id"]
for _ in range(100):
    record=get("/captures/"+cid)
    if record["status"] in ("complete","failed"):
        break
    time.sleep(.2)
assert record["status"]=="complete",record
summary=get("/captures/"+cid+"/summary")
print(json.dumps(summary))
assert summary["packets"]==3
assert summary["frame_bytes"]==126
assert summary["protocols"]=={"ARP":2,"UDP":1}
assert summary["first_epoch"]=="1700000000.123456000"
assert summary["last_epoch"]=="1700000002.123456000"
assert record["sha256"]==hashlib.sha256(capture).hexdigest()
assert len((root/"output"/(cid+".jsonl")).read_text().splitlines())==3
assert cid in get("/captures")
print("API integration assertions passed",cid)
