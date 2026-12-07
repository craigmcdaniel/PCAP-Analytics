---
id: OSIRIS-KIBANA-TEMPORAL-MILESTONE-001
project: OSIRIS
type: milestone
created: 2026-12-05
---

# Milestone: wire-to-Kibana temporal analytics — 2026-12-05

## Acceptance evidence
Three real CPAI fixtures, 235 occupied one-second buckets, 48908 packets and 47420189 frame bytes. DuckDB, Grafana and Elasticsearch packet totals agree. Elasticsearch replay created zero duplicates (235 updates). Original capture timestamps and capture UUIDs retained.

User executed the Data Views API through authenticated Kibana Dev Tools in space es-space. Returned data view ID thoth-pcap-temporal-v1, name THOTH PCAP Temporal Analytics, index thoth-pcap-seconds-v1, time field @timestamp. All ten application fields recognized, searchable and aggregatable. Data view creation verified by returned API response; repeat creation not tested.

User-supplied Discover screenshots show aggregate ES|QL query returning 235 buckets, 48908 packets and 47420189 bytes in 43 ms; temporal record query returned 235 results in 38 ms. Zoomed timeline shows distinct capture activity during approximately 04:37–04:44 EST (09:37–09:44 UTC). These are observed query times, not benchmark guarantees. Screenshots confirm browser rendering of temporal records and chart, not a saved custom dashboard. Evidence is summarized here; screenshots are not committed.

## Scope
Temporal analytics proof of concept achieved. Separate packet and byte chart scales in future dashboards. Sparse buckets are not zero-filled. HTTP correlation discrepancy across TShark versions remains open; detection ground truth is not inferred from HTTP success. Transaction-level indexing, drill-down, Zeek correlation and image extraction are not implemented.

## Reproduction
See scripts/kibana-temporal-console.txt for successful Console provisioning and Discover queries. Use existing authenticated session in es-space; no changes to TLS or credentials. No raw captures, secrets or normalized records in Git.


## Related documents

- [ELASTIC-SECONDS-VALIDATION](ELASTIC-SECONDS-VALIDATION.md)
- [HISTORICAL-GRAFANA-VALIDATION](HISTORICAL-GRAFANA-VALIDATION.md)
- [PHASE-II-EMPIRICAL-VALIDATION](PHASE-II-EMPIRICAL-VALIDATION.md)
