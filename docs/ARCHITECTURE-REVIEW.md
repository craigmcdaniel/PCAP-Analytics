---
id: OSIRIS-ARCHITECTURE-REVIEW-001
project: OSIRIS
type: review
created: 2026-12-05
---

# Architectural review — 2026-12-05

## Verified
Upstream baseline 9fba59f; local pcap-scaffold branch. Docker server 28.1.1 responds; WSL lists Ubuntu and docker-desktop. Native TShark/Zeek not discovered on PATH (container/WSL availability unverified). H:\PCAP-Analytics does not yet exist. No application deployed or tested.

## Findings
- High: legacy installer and lifecycle scripts still target weather paths; do not execute until reviewed.
- High: upload limit is a constant only; enforce streaming byte limit, format validation, generated storage names, isolated parsing and job timeouts before accepting uploads.
- High: original capture timestamps must not be replaced by Prometheus scrape timestamps. Store normalized records separately; use Prometheus for bounded aggregate/job metrics.
- High: legacy Compose has anonymous Grafana access and a default password; local-only demo, no public exposure.
- Medium: preserve original captures by hash, record parser/config versions and output hashes. Avoid payload export by default.
- Medium: prefer TShark first; Zeek and Elastic are optional later additions. Historical visualization can use a timestamp-aware data source; do not promise packet-resolution Prometheus charts.
- Medium: Windows-to-WSL storage mapping, free capacity and installer line endings require verification.

## Monday demo acceptance (proposed)
One authorized or synthetic capture, local upload up to 50 MB, processing status, packet count and protocol/time-window summary, timestamp-preserving export, one verified visualization. Show source, documentation, tests and reproducible setup. No live capture, public hosting or AI prediction required. Keep a precomputed fixture report as fallback.

## Decision gates
Confirm data format and dashboard data source before implementation; verify runtime mounts and parser availability; test before claiming readiness. No test results or performance guarantees yet.


## Related documents

- [ARCHITECTURE](ARCHITECTURE.md)
- [DECISIONS](DECISIONS.md)
- [MIGRATION](MIGRATION.md)
