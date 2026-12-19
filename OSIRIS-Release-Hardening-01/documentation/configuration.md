# Configuration reference

The processor reads PCAP data from its configured storage root, defaulting to /data. PCAP_MAX_BYTES limits upload size and defaults to 50,000,000 bytes. PCAP_PORT selects the HTTP API port and defaults to 9190. PCAP_DATA_DIR selects the persistent data root.

Only synthetic examples are shown here. Keep source captures read-only where possible and persist normalized results separately. No authentication is currently provided by the API.