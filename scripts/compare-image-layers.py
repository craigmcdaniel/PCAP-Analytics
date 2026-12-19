import hashlib, json, sys, tarfile, io
from pathlib import Path

def load(path):
    outer=tarfile.open(path, "r")
    manifest=json.load(outer.extractfile("manifest.json"))[0]
    out=[]
    for layer in manifest["Layers"]:
        blob=outer.extractfile(layer).read()
        entries={}
        with tarfile.open(fileobj=io.BytesIO(blob), mode="r:*") as inner:
            for m in inner.getmembers():
                data=b""
                if m.isfile():
                    f=inner.extractfile(m)
                    data=f.read() if f else b""
                entries[m.name]=(hashlib.sha256(data).hexdigest(),m.size,m.mtime,m.mode,m.uid,m.gid,m.type,m.linkname)
        out.append(entries)
    return out
a,b=map(load,sys.argv[1:3])
for i,(la,lb) in enumerate(zip(a,b),1):
    if la==lb:
        print(f"layer {i}: identical")
        continue
    keys=sorted(set(la)|set(lb))
    diffs=[k for k in keys if la.get(k)!=lb.get(k)]
    print(f"layer {i}: {len(diffs)} differing entries")
    for k in diffs[:80]:
        print(" ",k,"A=",la.get(k),"B=",lb.get(k))
    if len(diffs)>80: print("  ...")
