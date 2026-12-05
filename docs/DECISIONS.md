# Architecture decisions

- ADR-001 Accepted: derive from THOTH Weather rather than rebuild infrastructure.
- ADR-002 Accepted: remove weather workload; PCAP becomes primary workload.
- ADR-003 Accepted: initial upload ceiling 50 MB; proposed exact interpretation 50,000,000 bytes.
- ADR-004 Proposed: preserve original timestamps and immutable source hashes.
- ADR-005 Proposed: separate analytics appliance from AI research.
- ADR-006 Proposed: Prometheus for bounded aggregate metrics; detailed events in files, optional Elastic.
- ADR-007 Proposed: local source on G:, bulk data on H:; verify runtime mounts before deployment.

Accepted means explicitly agreed in conversation; proposed decisions require review.
