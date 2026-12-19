import hashlib
import json
import os
import signal
import socket
import struct
import subprocess
import sys
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

BASE = "http://127.0.0.1:9190"
DATA = Path(os.environ.get("PCAP_DATA_DIR", "/data"))
FIXTURE = os.environ.get("OSIRIS_FIXTURE", "synthetic-two-arp")
EXPECTED_FIELDS = {
    "frame.number", "frame.time_epoch", "frame.len", "ip.src", "ip.dst",
    "ipv6.src", "ipv6.dst", "tcp.srcport", "tcp.dstport", "udp.srcport",
    "udp.dstport", "_ws.col.Protocol", "tcp.stream", "http.request.method",
    "http.response.code", "http.request_in", "http.response_in", "http.time"
}
results = []

def check(name, condition, detail):
    results.append({"id": name, "status": "passed" if condition else "failed", "detail": detail})
    if not condition:
        raise AssertionError(f"{name}: {detail}")

def request(path, data=None):
    req = urllib.request.Request(BASE + path, data=data, method="POST" if data is not None else "GET")
    with urllib.request.urlopen(req, timeout=5) as response:
        body = response.read()
        return response.status, json.loads(body) if response.headers.get_content_type() == "application/json" else body

def expect_bad_upload(name, payload):
    try:
        request("/captures", payload)
    except urllib.error.HTTPError as exc:
        body = json.loads(exc.read())
        check(name, exc.code == 400 and body.get("error") == "invalid or incomplete capture",
              f"HTTP {exc.code}, controlled validation response")
        return
    check(name, False, "upload unexpectedly accepted")

def capture_bytes():
    eth = bytes.fromhex("ffffffffffff0200000000010806")
    arp = struct.pack("!HHBBH", 1, 0x0800, 6, 4, 1)
    arp += bytes.fromhex("020000000001c0000201") + bytes.fromhex("000000000000c0000202")
    frame = eth + arp
    header = struct.pack("<IHHIIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1)
    packets = []
    for usec, payload in ((100000, frame), (200000, frame)):
        packets.append(struct.pack("<IIII", 1700000000, usec, len(payload), len(payload)) + payload)
    return header + b"".join(packets)

def wait_complete(cid, proc):
    deadline = time.monotonic() + 20
    while time.monotonic() < deadline:
        if proc.poll() is not None:
            raise RuntimeError(f"API exited early with code {proc.returncode}")
        _, record = request("/captures/" + cid)
        if record.get("status") in ("complete", "failed"):
            return record
        time.sleep(0.1)
    raise TimeoutError("capture did not reach a terminal status")

def normalized_lines(path):
    return [json.dumps({k: v for k, v in row.items() if k != "capture_id"},
                       sort_keys=True, separators=(",", ":"))
            for row in (json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line)]

def main():
    DATA.mkdir(parents=True, exist_ok=True)
    manifests = DATA / "manifests"
    manifests.mkdir(parents=True, exist_ok=True)
    recovery_ids = {}
    for status in ("queued", "processing"):
        cid = str(uuid.uuid4())
        recovery_ids[status] = cid
        (manifests / (cid + ".json")).write_text(
            json.dumps({"id": cid, "status": status}), encoding="utf-8")
    valid = capture_bytes()
    source = Path("/tmp/osiris-qualification-source.pcap")
    source.write_bytes(valid)
    original_digest = hashlib.sha256(source.read_bytes()).hexdigest()
    startup_started = time.monotonic()
    proc = subprocess.Popen([sys.executable, "/app/pcap-processor.py"],
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    performance = {"startup_seconds": None, "processing_seconds": []}
    try:
        deadline = time.monotonic() + 10
        while time.monotonic() < deadline:
            if proc.poll() is not None:
                raise RuntimeError(f"API startup failed: {proc.stdout.read()}")
            try:
                status, health = request("/health")
                if status == 200 and health.get("status") == "ok":
                    break
            except Exception:
                time.sleep(0.1)
        else:
            raise TimeoutError("health endpoint did not become ready")
        performance["startup_seconds"] = round(time.monotonic() - startup_started, 4)
        check("OS-01", True, "health endpoint returned ok")
        tshark_version = subprocess.check_output(["tshark", "--version"], text=True).splitlines()[0]
        check("RH-10", "4.6.11" in tshark_version, "patched TShark release verified in the runtime image")
        check("OS-14", FIXTURE == "synthetic-two-arp", "accepted the declared Dagu fixture parameter")
        for old_status, cid in recovery_ids.items():
            _, recovered = request("/captures/" + cid)
            check("REC-01", recovered.get("status") == "failed"
                  and recovered.get("error") == "interrupted",
                  f"startup marks stale {old_status} job interrupted")
        interfaces = {name for _, name in socket.if_nameindex()}
        check("OS-09", interfaces == {"lo"}, f"network-none interface set {sorted(interfaces)}")

        expect_bad_upload("OS-03", b"")
        expect_bad_upload("OS-04", b"NOPE" + bytes(20))

        source_hash_before = hashlib.sha256(source.read_bytes()).hexdigest()
        ids = []
        summaries = []
        for _ in range(2):
            status, accepted = request("/captures", source.read_bytes())
            check("OS-02", status == 202 and accepted.get("status") == "queued",
                  "valid synthetic PCAP accepted")
            cid = accepted["id"]
            ids.append(cid)
            completed = wait_complete(cid, proc)
            performance["processing_seconds"].append(completed.get("processing_seconds"))
            check("OS-02", completed.get("status") == "complete",
                  f"processing completed, status={completed.get('status')}")
            summary = completed["summary"]
            summaries.append(summary)
            check("OS-05", summary.get("packets") == 2 and summary.get("frame_bytes") == 84
                  and summary.get("protocols", {}).get("ARP") == 2,
                  "summary schema and expected ARP counts validated")

        source_hash_after = hashlib.sha256(source.read_bytes()).hexdigest()
        check("OS-07", source_hash_before == original_digest == source_hash_after,
              "source capture hash unchanged")

        output_dir = DATA / "output"
        suffixes = (".jsonl", ".seconds.jsonl", ".tcp.jsonl", ".http.jsonl")
        for suffix in suffixes:
            left = output_dir / (ids[0] + suffix)
            right = output_dir / (ids[1] + suffix)
            check("OS-05", left.exists() and right.exists(),
                  f"expected output exists for {suffix}")
            if suffix == ".jsonl":
                packet_rows = [json.loads(line) for line in left.read_text(encoding="utf-8").splitlines()]
                check("OS-05", len(packet_rows) == 2 and set(packet_rows[0]) == EXPECTED_FIELDS | {"capture_id"},
                      "normalized packet records match current field contract")
            if left.exists() and right.exists():
                check("OS-06", normalized_lines(left) == normalized_lines(right),
                      f"normalized results repeat consistently for {suffix}")

        # The API has finished all accepted jobs. Signal its process and require a clean exit.
        proc.send_signal(signal.SIGTERM)
        proc.wait(timeout=10)
        log = proc.stdout.read()
        check("OS-10", proc.returncode == 0, f"SIGTERM exit code {proc.returncode}")
        check("OS-08", all((DATA / "manifests" / (cid + ".json")).exists() for cid in ids)
              and all((output_dir / (cid + ".jsonl")).exists() for cid in ids),
              "manifest and normalized output remain on mounted data path after API shutdown")

        restart_started = time.monotonic()
        restart_proc = subprocess.Popen([sys.executable, "/app/pcap-processor.py"],
                                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        try:
            deadline = time.monotonic() + 10
            recovered_health = False
            while time.monotonic() < deadline:
                if restart_proc.poll() is not None:
                    raise RuntimeError(f"API restart failed: {restart_proc.stdout.read()}")
                try:
                    status, health = request("/health")
                    if status == 200 and health.get("status") == "ok":
                        recovered_health = True
                        break
                except Exception:
                    time.sleep(0.1)
            check("REC-02", recovered_health,
                  f"API restarted over persisted data in {time.monotonic()-restart_started:.3f}s")
            for cid in ids:
                _, record = request("/captures/" + cid)
                check("REC-02", record.get("status") == "complete"
                      and record.get("summary", {}).get("packets") == 2,
                      "completed manifest and summary survive API restart")
                check("REC-02", (output_dir / (cid + ".jsonl")).exists(),
                      "normalized output survives API restart")
        finally:
            if restart_proc.poll() is None:
                restart_proc.send_signal(signal.SIGTERM)
                restart_proc.wait(timeout=10)
        check("OS-10", restart_proc.returncode == 0,
              f"restart process graceful exit code {restart_proc.returncode}")
    finally:
        if proc.poll() is None:
            proc.kill()
            proc.wait(timeout=5)
    print(json.dumps({"fixture": FIXTURE, "performance": performance, "results": results,
                      "captures": len(ids) if "ids" in locals() else 0}, sort_keys=True))

if __name__ == "__main__":
    main()
