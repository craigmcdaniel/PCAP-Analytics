---
id: OSIRIS-ELASTIC-SECONDS-VALIDATION-001
project: OSIRIS
type: validation
created: 2026-12-05
---

# Elasticsearch temporal fixture validation — 2026-12-05

Base checkpoint 0454de4. Exported 235 sparse one-second aggregate records representing 48908 packets and 47420189 frame bytes. Export 106691 bytes, SHA256 02d2d155e9856f5668fa88f33c9eccd79a42327e9b53cba423a0ceb1773eeb61. Existing authenticated SMB access from CHARON to INFINITY enabled copy to F:\Observation; destination hash matched. No raw payloads transferred, no new port or share created.

Authenticated ES cluster health yellow, one node, 72 active primary shards, zero unassigned primaries, two unassigned replicas, zero pending tasks. Created thoth-pcap-seconds-v1 with strict mapping, one primary and zero replicas. UTC bucket timestamps preserved as date fields; document IDs SHA256(capture UUID:bucket epoch). Local WSL import uses existing Docker network address; address is runtime-specific, not a persistent transport contract.

| Fixture | Documents | Packets |
|---|---:|---:|
| CPAI-5000 | 59 | 4599 |
| CPAI-25000 | 65 | 6451 |
| CPAI-49000 | 111 | 37858 |
| Total | 235 | 48908 |

First bulk import created 235, second updated 235 and created zero. Both returned no bulk item errors; independent ES search aggregations confirmed 235 documents, 48908 packets, 47420189 frame bytes. Idempotency demonstrated for these fixture IDs. Existing cluster replica settings unchanged.

Scripts: export-elastic-seconds.py and import-elastic-seconds.py. Import is intentionally fixture-specific, validates known export hash and expected totals, requires caller-provided ES authorization environment variable. Bootstrap used user-authorized administrative credentials via remote execution; credentials not written to scripts or Git. Command execution history may contain authentication material; rotate bootstrap password when appropriate. Dedicated least-privilege indexing identity, durable transport, Kibana data view and visualization, timestamp query parity and HTTP discrepancy resolution remain pending. Kibana HTTPS endpoint reachable from INFINITY but certificate untrusted by client. No security configuration changed. PNY recovery directories initialized, sensitive backup not yet performed.


## Related documents

- [TEMPORAL-AGGREGATION](TEMPORAL-AGGREGATION.md)
- [KIBANA-TEMPORAL-MILESTONE](KIBANA-TEMPORAL-MILESTONE.md)
