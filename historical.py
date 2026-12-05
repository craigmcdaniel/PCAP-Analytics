"""Read-only historical queries over completed capture artifacts."""
import json
from pathlib import Path
import duckdb

DATASETS = {"seconds":"seconds", "tcp":"tcp", "http":"http"}
def query(root, cid, dataset, start=None, end=None):
    from uuid import UUID
    if str(UUID(cid)) != cid or dataset not in DATASETS:
        raise ValueError("Invalid capture or dataset")
    manifest = json.loads((root/"manifests"/(cid+".json")).read_text())
    if manifest["status"] != "complete":
        raise ValueError("Capture not complete")
    path = root/"output"/(cid+"."+DATASETS[dataset]+".jsonl")
    if path.stat().st_size == 0:
        return []
    with duckdb.connect(":memory:", config={"memory_limit":"256MB","threads":"2"}) as db:
        sql = "SELECT * FROM read_json_auto(?, format='newline_delimited', sample_size=-1)"
        args = [str(path)]
        if dataset == "seconds":
            sql += " WHERE bucket_epoch >= ? AND bucket_epoch < ? ORDER BY bucket_epoch"
            args += [int(start),int(end)]
        sql += " LIMIT 10001"
        result = db.execute(sql,args)
        names = [c[0] for c in result.description]
        rows = result.fetchall()
        if len(rows)>10000:
            raise ValueError("Query exceeds row limit")
        return [dict(zip(names,row)) for row in rows]
