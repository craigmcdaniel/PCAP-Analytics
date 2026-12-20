import json
import signal
import threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit, parse_qs
from historical import query
from decimal import Decimal, InvalidOperation
from processor.grafana_views import view
ROOT=Path("/data")
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            url=urlsplit(self.path)
            args=parse_qs(url.query)
            if url.path=="/health":
                result={"status":"ok"}
            elif url.path=="/captures":
                result=[]
                for p in sorted((ROOT/"manifests").glob("*.json")):
                    if p.name.endswith(".capture.json"):
                        continue
                    r=json.loads(p.read_text())
                    if r.get("status")=="complete" and (ROOT/"output"/(p.stem+".seconds.jsonl")).exists():
                        summary = r.get("summary", {})
                        try:
                            first = int(Decimal(summary["first_epoch"]) * 1000)
                            end = int(Decimal(summary["last_epoch"]) * 1000) + 1000
                        except (KeyError, TypeError, ValueError, InvalidOperation, OverflowError):
                            first = end = None
                        result.append({"capture_id":p.stem, "first_ms":first, "end_ms":end})
            elif url.path in ("/explorer/overview", "/explorer/seconds", "/explorer/point",
                              "/explorer/frames", "/explorer/http"):
                required = {"capture_id", "from_ms", "to_ms", "point_ms"}
                args = parse_qs(url.query, keep_blank_values=True, strict_parsing=True, max_num_fields=4)
                if set(args) != required or any(len(v) != 1 for v in args.values()):
                    raise ValueError("Invalid explorer query")
                result = [] if not args["capture_id"][0] else view(
                    ROOT, args["capture_id"][0], url.path.rsplit("/", 1)[1],
                    args["from_ms"][0], args["to_ms"][0], args["point_ms"][0])
            elif url.path in ("/seconds","/tcp","/http"):
                result=query(ROOT,args["capture_id"][0],url.path[1:],
                    args.get("start",["-62135596800"])[0],args.get("end",["253402300800"])[0])
            else:
                return self.reply(404,{"error":"not found"})
            self.reply(200,result)
        except (ValueError,KeyError,OSError):
            self.reply(400,{"error":"invalid query or unavailable dataset"})
        except Exception:
            self.reply(500,{"error":"query failed"})
    def reply(self,status,result):
        body=json.dumps(result,default=str).encode()
        self.send_response(status)
        self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(body)))
        self.end_headers()
        self.wfile.write(body)
if __name__=="__main__":
    with HTTPServer(("0.0.0.0",9191),Handler) as server:
        def stop(signum, frame):
            threading.Thread(target=server.shutdown, daemon=True).start()
        signal.signal(signal.SIGTERM, stop)
        server.serve_forever()
