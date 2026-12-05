import hashlib
import uuid
from datetime import datetime, timezone
from .config import ROOT, MAX_BYTES
from .storage import save

MAGIC = {bytes.fromhex(x) for x in ("d4c3b2a1","a1b2c3d4","4d3cb2a1","a1b23c4d","0a0d0d0a")}

def ingest(stream, length):
    if not 24 <= length <= MAX_BYTES:
        raise ValueError("Invalid capture size")
    cid = str(uuid.uuid4())
    path = ROOT / "captures" / "incoming" / (cid + ".pcap")
    digest = hashlib.sha256()
    try:
        with path.open("xb") as out:
            head = stream.read(4)
            if head not in MAGIC:
                raise ValueError("Invalid capture header")
            out.write(head)
            digest.update(head)
            remaining = length - 4
            while remaining:
                chunk = stream.read(min(65536, remaining))
                if not chunk:
                    raise ValueError("Incomplete upload")
                out.write(chunk)
                digest.update(chunk)
                remaining -= len(chunk)
        record = {"id":cid,"sha256":digest.hexdigest(),"bytes":length,
                  "status":"queued","received_at":datetime.now(timezone.utc).isoformat()}
        save(record)
        return record
    except Exception:
        path.unlink(missing_ok=True)
        raise
