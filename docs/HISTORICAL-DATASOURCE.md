---
id: OSIRIS-HISTORICAL-DATASOURCE-001
project: OSIRIS
type: design
created: 2026-12-05
---

# Historical query foundation
2026-12-05. Separate Debian slim Python container with DuckDB 1.4.4 pinned, non-root UID 10001. historical.query reads completed capture JSONL on demand using in-memory DuckDB; no persistent database or index yet. Canonical UUID and dataset allowlist, parameterized paths and time bounds, half-open UTC epoch interval for seconds, 10000 row maximum, 256MB DuckDB memory setting and two threads. Empty artifacts return empty results. Synthetic isolated container test passed range filtering, packet totals, empty ranges/datasets and invalid ID rejection. Grafana adapter, Compose service, read-only runtime mount, concurrency controls, explicit schema for sparse protocol maps and real capture validation remain pending. No arbitrary SQL endpoint exposed. Existing running services unchanged.


## Related documents

- [DATA-MODEL](DATA-MODEL.md)
- [TEMPORAL-AGGREGATION](TEMPORAL-AGGREGATION.md)
