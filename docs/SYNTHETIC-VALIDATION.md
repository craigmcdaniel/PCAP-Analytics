---
id: OSIRIS-SYNTHETIC-VALIDATION-001
project: OSIRIS
type: validation
created: 2026-12-05
---

# Synthetic fixture validation

2026-12-05: isolated non-root container, network disabled, temporary storage. Generated two synthetic Ethernet ARP frames with documentation-range addresses, 42 bytes each. Expected and observed: 2 packets, 84 frame bytes, ARP 2, first epoch 1700000000.123456000, last epoch 1700000001.654321000. SHA256 manifest and two JSONL records verified. Exit 0. Direct ingestion/dissection test only; HTTP API, queue, persistent H storage integration and mixed protocols remain to be tested. No live traffic captured.


## Related documents

- [TEST-PLAN](TEST-PLAN.md)
- [PROCESSOR-VALIDATION](PROCESSOR-VALIDATION.md)
- [API-VALIDATION](API-VALIDATION.md)
