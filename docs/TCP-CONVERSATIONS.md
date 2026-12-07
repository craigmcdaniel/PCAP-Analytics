---
id: OSIRIS-TCP-CONVERSATIONS-001
project: OSIRIS
type: design
created: 2026-12-05
---

# TCP conversation aggregation
2026-12-05. Derived output/<capture-id>.tcp.jsonl groups normalized TCP packets by capture ID and TShark tcp.stream. Canonical endpoints are lexically sorted address/port pairs, not client/server roles. Directional packet counts and frame bytes, first/last exact epoch and observed duration are retained. Frame bytes include retransmissions and headers; duration is observed span, not necessarily connection lifetime. Non-TCP rows excluded. Output is deterministic and atomically replaced. Memory scales with stream count. Synthetic normalized-row tests cover stream zero, reversed direction, reused endpoint pair in distinct streams, out-of-order timestamps, non-TCP exclusion and rebuild. Existing synthetic TShark test is ARP only; real TCP dissection, IPv6, encapsulation and HTTP correlation remain unvalidated. Running Compose processor unchanged.


## Related documents

- [DATA-MODEL](DATA-MODEL.md)
- [HTTP-TRANSACTIONS](HTTP-TRANSACTIONS.md)
