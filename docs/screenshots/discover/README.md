---
id: OSIRIS-SCREENSHOTS-DISCOVER-001
project: OSIRIS
type: evidence-index
created: 2026-12-05
---

# Kibana Discover screenshots

Reference deployment, December 5, 2026. These supplement the dashboard walkthrough with direct document inspection and ad hoc ES|QL queries.

| Screenshot | Evidence |
| --- | --- |
| [HTTP document discovery](01-http-document-discovery.png) | 1,747 indexed transactions, including capture identity, source hash, timestamps and frame references. |
| [Second-level selection](02-esql-second-selection.png) | 35 transactions in bucket 1796463782 of the largest capture; query displayed 21 ms and one warning. |
| [Capture latency statistics](03-esql-latency-statistics.png) | Selected capture/time range: approximately 1.33k transactions, mean 13.56 ms, p95 18.26 ms and maximum 109.53 ms; query displayed 21 ms and one warning. |

Query durations are observations, not performance benchmarks. The warning details have not been investigated. These screenshots contain normalized metadata rather than raw packet payloads. Taskbar chrome was cropped from two images.


## Related documents

- [KIBANA-TEMPORAL-MILESTONE](../../KIBANA-TEMPORAL-MILESTONE.md)
- [FRAME-EVIDENCE-VALIDATION](../../FRAME-EVIDENCE-VALIDATION.md)
