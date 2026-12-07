---
id: OSIRIS-API-VALIDATION-001
project: OSIRIS
type: validation
created: 2026-12-05
---

# HTTP integration validation

2026-12-05: temporary non-root container, network none, internal loopback HTTP, isolated H drive bind mount. Health 200, upload 202, status complete, summary and listing 200. Synthetic 198-byte capture: 3 packets, 126 frame bytes, ARP 2 and UDP 1, exact epoch range 1700000000.123456000 to 1700000002.123456000. Processing 0.295168281 seconds. Host independently verified SHA256 and three JSONL records. Evidence retained under H:/PCAP-Analytics/integration-dadfe4a4-40c7-4682-ba54-e71619132a15. Container removed. No persistent services started. Boundary, malformed input, concurrency, restart and real traffic tests remain outstanding.


## Related documents

- [PROCESSOR-VALIDATION](PROCESSOR-VALIDATION.md)
- [TEST-PLAN](TEST-PLAN.md)
- [SYNTHETIC-VALIDATION](SYNTHETIC-VALIDATION.md)
