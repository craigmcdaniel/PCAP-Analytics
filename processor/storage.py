import json
import os
import uuid
from .config import ROOT

def manifest_path(cid):
    return ROOT / "manifests" / (str(uuid.UUID(cid)) + ".json")

def save(record):
    path = manifest_path(record["id"])
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(record, indent=2), encoding="utf-8")
    os.replace(temp, path)

def load(cid):
    return json.loads(manifest_path(cid).read_text(encoding="utf-8"))
