import json
import signal
import threading
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit, parse_qs
from historical import query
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
                        result.append({"capture_id":p.stem})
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
