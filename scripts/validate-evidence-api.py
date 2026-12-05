"""Exercise the local adapter on a temporary loopback port."""
import sys
import json
from pathlib import Path
from threading import Thread
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from decimal import Decimal
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from processor.evidence_api import make_server
from processor.evidence import FIELDS

root = Path(r"H:\PCAP-Analytics")
cid = "fb11ad1c-7bcb-460b-baef-bbbc373afb3c"
with make_server(root) as server:
    assert server.server_address[0] == "127.0.0.1"
    worker = Thread(target=server.serve_forever, daemon=True)
    worker.start()
    base = f"http://127.0.0.1:{server.server_port}"
    path = f"/captures/{cid}/frames"
    def call(route, status=200, headers=None, method="GET"):
        try:
            response = urlopen(Request(base + route, headers=headers or {}, method=method), timeout=10)
        except HTTPError as exc:
            response = exc
        with response:
            assert response.status == status, (route, response.status, status)
            assert response.headers["Cache-Control"] == "no-store"
            return json.load(response)
    try:
        assert call("/health")["status"] == "ok"
        evidence = call(path + "?number=16444&number=16447")
        req, res = evidence["frames"]
        assert evidence["capture_id"] == cid
        assert evidence["source_sha256"].lower() == "2d349871906555f1f55e75501117a3deb0bd7b4dd18a8690dd704ed4d4fe0711"
        assert all(set(row) == set(FIELDS) for row in evidence["frames"])
        assert res["http.request_in"] == req["frame.number"] == "16444"
        assert res["frame.number"] == "16447"
        latency = (Decimal(res["frame.time_epoch"]) - Decimal(req["frame.time_epoch"])) * 1000
        assert latency == Decimal("12.091")
        print("PASS: health, exact frame pair, source hash, field allowlist and latency", latency)
        for route, status in [(path,400),(path+"?number=0",400),(path+"?number=1&number=1",400),
                              (path+"?number=99999999",404),(path+"?"+ "&".join(f"number={n}" for n in range(1,66)),400),
                              ("/captures/not-a-uuid/frames?number=1",404),("/unknown",404)]:
            call(route,status)
        call(path+"?number=1",403,{"Host":"example.invalid"})
        call(path+"?number=1",403,{"Origin":"https://example.invalid"})
        call(path,405,method="POST")
        print("PASS: ten negative HTTP cases")
    finally:
        server.shutdown()
        worker.join(timeout=5)
print("PASS: temporary listener closed")
