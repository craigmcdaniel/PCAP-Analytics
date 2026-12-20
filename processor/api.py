import json
import queue
import re
import signal
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
from .config import ROOT, PORT, MAX_BYTES
from .storage import load, save
from .ingestion import ingest
from .dissector import process
from .explorer import read_page

jobs = queue.Queue(maxsize=8)
slots = threading.BoundedSemaphore(8)
lock = threading.Lock()
stats = {"completed_total": 0, "failed_total": 0, "packets_total": 0, "frame_bytes_total": 0, "processing_seconds_total": 0, "active": 0, "last_seconds": 0, "last_packets": 0, "last_frame_bytes": 0}
protocols = {}

def metrics():
    with lock:
        lines = ["# TYPE pcap_queue_depth gauge", f"pcap_queue_depth {jobs.qsize()}"]
        for key, value in stats.items():
            kind = "counter" if key.endswith("_total") else "gauge"
            lines.extend([f"# TYPE pcap_{key} {kind}", f"pcap_{key} {value}"])
        lines.append("# TYPE pcap_protocol_packets_total counter")
        for key, value in sorted(protocols.items()):
            lines.append("pcap_protocol_packets_total{protocol=" + json.dumps(key) + "} " + str(value))
        return "\n".join(lines) + "\n"


def worker():
    while True:
        cid = jobs.get()
        record = load(cid)
        record["status"] = "processing"
        save(record)
        start = time.monotonic()
        with lock:
            stats["active"] = 1
        try:
            record["summary"] = process(cid)
            record["status"] = "complete"
        except Exception as exc:
            record["status"] = "failed"
            record["error"] = type(exc).__name__
        finally:
            record["processing_seconds"] = time.monotonic()-start
            save(record)
            with lock:
                stats["active"] = 0
                stats["last_seconds"] = record["processing_seconds"]
                stats["processing_seconds_total"] += record["processing_seconds"]
                stats[record["status"] + "d_total" if record["status"] == "complete" else "failed_total"] += 1
                if record["status"] == "complete":
                    summary = record["summary"]
                    for key in ("packets", "frame_bytes"):
                        stats[key + "_total"] += summary[key]
                        stats["last_" + key] = summary[key]
                    for key, count in summary["protocols"].items():
                        protocols[key] = protocols.get(key, 0) + count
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
        try:
            url = urlsplit(self.path)
            match = re.fullmatch(r"/captures/([0-9a-f-]{36})/(timeline|frames)", url.path)
            if match:
                return self.reply(200, read_page(ROOT, match[1], match[2], url.query))
        except FileNotFoundError:
            return self.reply(404, {"error": "capture view not found"})
        except (ValueError, KeyError, OSError):
            return self.reply(400, {"error": "invalid query or unavailable capture view"})
        if self.path == "/health":
            return self.reply(200,{"status":"ok"})
        if self.path == "/metrics":
            return self.reply(200,metrics(),"text/plain")
        if self.path == "/captures":
            return self.reply(200,[p.stem for p in (ROOT/"manifests").glob("*.json") if not p.name.endswith(".capture.json")])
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
        if path.name.endswith(".capture.json"):
            continue
        record = load(path.stem)
        if record["status"] in ("queued","processing"):
            record["status"] = "failed"
            record["error"] = "interrupted"
            save(record)
    threading.Thread(target=worker,daemon=True).start()
    with ThreadingHTTPServer(("0.0.0.0",PORT),Handler) as server:
        def stop(signum, frame):
            threading.Thread(target=server.shutdown, daemon=True).start()
        signal.signal(signal.SIGTERM, stop)
        server.serve_forever()
        jobs.join()
