"""Local-only read-only frame evidence HTTP adapter."""
import argparse
import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from .evidence import resolve_frames

def make_server(root, port=0):
    root = Path(root)
    class Handler(BaseHTTPRequestHandler):
        def setup(self):
            super().setup()
            self.connection.settimeout(5)

        def log_message(self, format, *args):
            pass

        def reply(self, status, value):
            data = json.dumps(value).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.headers.get("Host") != f"127.0.0.1:{self.server.server_port}" or self.headers.get("Origin"):
                return self.reply(403, {"error": "local access only"})
            if len(self.path) > 4096:
                return self.reply(414, {"error": "request too long"})
            if self.path == "/health":
                return self.reply(200, {"status": "ok", "scope": "normalized_metadata_only"})
            try:
                url = urlsplit(self.path)
                match = re.fullmatch(r"/captures/([0-9a-fA-F-]{36})/frames", url.path)
                if not match or url.netloc or url.scheme:
                    return self.reply(404, {"error": "not found"})
                params = parse_qs(url.query, strict_parsing=True, max_num_fields=64)
                numbers = params.get("number", [])
                if set(params) != {"number"} or not all(re.fullmatch(r"[1-9][0-9]{0,9}", n) for n in numbers):
                    return self.reply(400, {"error": "invalid frame selection"})
                frames = [int(n) for n in numbers]
                if len(frames) != len(set(frames)):
                    return self.reply(400, {"error": "duplicate frame selection"})
                return self.reply(200, resolve_frames(root, match[1], frames))
            except (FileNotFoundError, LookupError):
                return self.reply(404, {"error": "evidence not found"})
            except ValueError:
                return self.reply(400, {"error": "invalid or unavailable evidence"})
            except (OSError, KeyError):
                return self.reply(500, {"error": "evidence unavailable"})

        def do_POST(self):
            return self.reply(405, {"error": "read only"})

    return HTTPServer(("127.0.0.1", port), Handler)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True)
    parser.add_argument("--port", type=int, default=9192)
    args = parser.parse_args()
    with make_server(args.root, args.port) as server:
        server.serve_forever()

if __name__ == "__main__":
    main()
