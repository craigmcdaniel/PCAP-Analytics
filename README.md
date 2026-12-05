# PCAP Analytics

Local derivative of THOTH Weather (upstream commit 9fba59f).
INFINITY / WSL2 / Docker Desktop; optional Elasticsearch and Kibana on CHARON.
Source: G:\Projects\PCAP-Analytics
Bulk data: H:\PCAP-Analytics (not tracked).
Target: offline PCAP/PCAPNG uploads up to 50 MB (50,000,000 bytes).

## Status: temporal analytics proof of concept validated
Three real CPAI captures, 48908 packets, 235 sparse one-second buckets. TShark normalization, HTTP correlation, DuckDB historical queries, Prometheus operations and Grafana historical queries operational. Elasticsearch import and replay validated; Kibana Discover browser validation confirms identical totals and original temporal activity.

See [milestone](docs/KIBANA-TEMPORAL-MILESTONE.md), [empirical validation](docs/PHASE-II-EMPIRICAL-VALIDATION.md), [Elastic validation](docs/ELASTIC-SECONDS-VALIDATION.md) and [session handoff](docs/SESSION-HANDOFF-2026-12-05.md).

Not production-ready: cross-version HTTP discrepancy, repeatable deployment, restricted indexing identity, boundary/concurrency tests, transaction drill-down and Zeek integration remain open. Do not run legacy installer yet. Raw captures and secrets remain outside Git.
