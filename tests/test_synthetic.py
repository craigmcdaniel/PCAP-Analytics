import io
import struct
import tempfile
from pathlib import Path
import os

with tempfile.TemporaryDirectory() as directory:
    os.environ["PCAP_DATA_DIR"] = directory
    from processor.ingestion import ingest
    from processor.dissector import process
    from processor.storage import load
    root = Path(directory)
    for name in ("captures/incoming","output","manifests"):
        (root/name).mkdir(parents=True)
    # Synthetic Ethernet ARP request, no real network traffic.
    frame = bytes.fromhex("ffffffffffff02000000000108060001080006040001020000000001c0000201000000000000c0000202")
    capture = struct.pack("<IHHIIII",0xa1b2c3d4,2,4,0,0,65535,1)
    for seconds, micros in ((1700000000,123456),(1700000001,654321)):
        capture += struct.pack("<IIII",seconds,micros,len(frame),len(frame)) + frame
    record = ingest(io.BytesIO(capture),len(capture))
    result = process(record["id"])
    print(result)
    assert result["packets"] == 2
    assert result["frame_bytes"] == 84
    assert result["protocols"] == {"ARP":2}
    assert result["first_epoch"] == "1700000000.123456000"
    assert result["last_epoch"] == "1700000001.654321000"
    assert load(record["id"])["sha256"] == __import__("hashlib").sha256(capture).hexdigest()
    assert len((root/"output"/(record["id"]+".jsonl")).read_text().splitlines()) == 2
    print("Synthetic fixture assertions passed")
