---
id: OSIRIS-DECISIONS-001
project: OSIRIS
type: decisions
created: 2026-12-05
---

# Architecture decisions

- ADR-001 Accepted: derive from THOTH Weather rather than rebuild infrastructure.
- ADR-002 Accepted: remove weather workload; PCAP becomes primary workload.
- ADR-003 Accepted: initial upload ceiling 50 MB; proposed exact interpretation 50,000,000 bytes.
- ADR-004 Proposed: preserve original timestamps and immutable source hashes.
- ADR-005 Proposed: separate analytics appliance from AI research.
- ADR-006 Proposed: Prometheus for bounded aggregate metrics; detailed events in files, optional Elastic.
- ADR-007 Proposed: local source on G:, bulk data on H:; verify runtime mounts before deployment.

- ADR-008 Accepted: adopt OSIRIS (Observational System for Indexed Reconstruction of Internet Sessions) as the PCAP appliance identity. Preserve existing deployment and evidence identifiers until a separate migration is validated.
- ADR-009 Proposed: use versioned temporal anchors and evidence bundles for optional TMI enrichment; no Docker socket or mandatory TMI runtime dependency.

Accepted means explicitly agreed in conversation; proposed decisions require review.


## Related documents

- [ARCHITECTURE](ARCHITECTURE.md)
- [MIGRATION](MIGRATION.md)
