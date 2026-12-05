import json
import queue
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .config import ROOT, PORT, MAX_BYTES
from .storage import load, save
from .ingestion import ingest
from .dissector import process

jobs = queue.Queue(maxsize=8)
slots = threading.BoundedSemaphore(8)
lock = threading.Lock()

def worker():
    while True:
        cid = jobs.get()
        record = load(cid)
        record["status"] = "processing"
        save(record)
        start = time.monotonic()
        try:
            record["summary"] = process(cid)
            record["status"] = "complete"
        except Exception as exc:
            record["status"] = "failed"
            record["error"] = type(exc).__name__
        finally:
            record["processing_seconds"] = time.monotonic()-start
            save(record)
            jobs.task_done()
            slots.release()

class Handler(BaseHTTPRequestHandler):
    def setup(self):
        super().setup()
        self.connection.settimeout(30)

    def reply(self, status, value, kind="application/json"):
        body = (json.dumps(value) if kind=="application/json" else value).encode()
        self.send_response(status)
        self.send_header("Content-Type",kind)
        self.send_header("Content-Length",str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/captures":
            return self.reply(404,{"error":"not found"})
        if not slots.acquire(blocking=False):
            return self.reply(503,{"error":"queue full"})
        try:
            if self.headers.get("Transfer-Encoding"):
                raise ValueError("Transfer encoding unsupported")
            length = int(self.headers.get("Content-Length","0"))
            if length > MAX_BYTES:
                slots.release()
                return self.reply(413,{"error":"capture too large"})
            record = ingest(self.rfile,length)
            jobs.put_nowait(record["id"])
        except (ValueError,OSError):
            slots.release()
            return self.reply(400,{"error":"invalid or incomplete capture"})
        return self.reply(202,record)

    def do_GET(self):
        if self.path == "/health":
            return self.reply(200,{"status":"ok"})
        if self.path == "/metrics":
            return self.reply(200,"# TYPE pcap_queue_depth gauge\npcap_queue_depth "+str(jobs.qsize())+"\n","text/plain")
        if self.path == "/captures":
            return self.reply(200,[p.stem for p in (ROOT/"manifests").glob("*.json")])
        parts = self.path.strip("/").split("/")
        if len(parts) in (2,3) and parts[0]=="captures":
            try:
                record = load(parts[1])
                if len(parts)==2:
                    return self.reply(200,record)
                if parts[2]=="summary" and record["status"]=="complete":
                    return self.reply(200,record["summary"])
            except (ValueError,OSError):
                pass
        return self.reply(404,{"error":"not found"})

def main():
    for folder in ("captures/incoming","output","manifests"):
        (ROOT/folder).mkdir(parents=True,exist_ok=True)
    for path in (ROOT/"manifests").glob("*.json"):
        record = load(path.stem)
        if record["status"] in ("queued","processing"):
            record["status"] = "failed"
            record["error"] = "interrupted"
            save(record)
    threading.Thread(target=worker,daemon=True).start()
    ThreadingHTTPServer(("0.0.0.0",PORT),Handler).serve_forever()
