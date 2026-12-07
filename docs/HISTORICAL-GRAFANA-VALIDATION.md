---
id: OSIRIS-HISTORICAL-GRAFANA-VALIDATION-001
project: OSIRIS
type: validation
created: 2026-12-05
---

# Historical Grafana integration
2026-12-05. Historical HTTP service on internal port 9191, no published host port, read-only H data bind, non-root, 512MB container limit. Grafana Infinity datasource provisioned with allowed host historical:9191; plugin installed at startup (version not pinned yet). Dashboard thoth-network has three time-series panels: packets/s, frame bytes/s, min/avg/max frame size. Capture UUID textbox and time picker select historical data. Recreated Grafana and processor; Prometheus unchanged. Synthetic API integration capture 10a1c4e2-0efc-4258-9cf7-61a0952012c7 completed in 0.8343s, 3 packets, 126 bytes, 3 buckets. Historical API independently returned three rows. Authenticated Grafana query API returned HTTP 200 for all three panels with time fields 1700000000000,1700000001000,1700000002000 and expected values 1 packet/s and 42 bytes/s, all frame sizes 42. Browser rendering and variable interpolation not independently tested. TCP/HTTP panels, real capture validation, idle gap handling and plugin pinning pending. Historical API is internal-only but not authenticated; use only trusted local Compose network. Processor counters reset on recreation.


## Related documents

- [HISTORICAL-DATASOURCE](HISTORICAL-DATASOURCE.md)
- [OBSERVABILITY-VALIDATION](OBSERVABILITY-VALIDATION.md)
