---
id: OSIRIS-TEMPORAL-AGGREGATION-001
project: OSIRIS
type: design
created: 2026-12-05
---

# Temporal aggregation
2026-12-05: processor/temporal.py generates output/<capture-id>.seconds.jsonl from normalized packet JSONL after dissection. Each row is keyed by capture_id and integer UTC Unix bucket_epoch (floor of exact Decimal timestamp); bucket_seconds=1. Fields: packets, frame_bytes, min_frame_bytes, max_frame_bytes, avg_frame_bytes, protocols (packet counts by TShark display protocol). Frame bytes include link-layer overhead, not application payload. Sparse buckets omit idle seconds; downstream queries must explicitly fill gaps within observed capture bounds. Original packet timestamps and raw captures remain unchanged. Output sorted by capture ID and second, atomically replaced, deterministic rebuild. Memory scales with occupied buckets; no long-duration stress test yet. Existing captures require rebuild; no historical datasource or Grafana panel yet.
Validation: isolated Docker temporal test passed boundary nanoseconds, negative epoch, out-of-order rows, sparse gaps, conservation (4 packets, 260 bytes), deterministic rebuild and empty input. Existing TShark synthetic test passed (2 packets, 84 bytes, 2 buckets). Real CPAI captures not processed. Running Compose processor not recreated yet; new image built and tested separately.


## Related documents

- [DATA-MODEL](DATA-MODEL.md)
- [HISTORICAL-DATASOURCE](HISTORICAL-DATASOURCE.md)
