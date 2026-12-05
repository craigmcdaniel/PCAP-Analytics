import os
from pathlib import Path

ROOT = Path(os.environ.get("PCAP_DATA_DIR", "/data"))
MAX_BYTES = min(50_000_000, int(os.environ.get("PCAP_MAX_BYTES", "50000000")))
PORT = int(os.environ.get("PCAP_PORT", "9190"))
