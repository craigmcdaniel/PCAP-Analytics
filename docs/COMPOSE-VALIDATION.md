---
id: OSIRIS-COMPOSE-VALIDATION-001
project: OSIRIS
type: validation
created: 2026-12-05
---

# Compose validation

2026-12-05: docker compose config --quiet passed on INFINITY using temporary validation-only environment values. Service listing returned prometheus, grafana, pcap-processor. No containers started. H: bind directory and non-root write access remain unverified. Processor remains a stub; metrics endpoint not implemented. Legacy installer and lifecycle scripts must not be run. Resource limits are provisional. Grafana requires a unique deployment password; anonymous access disabled. All published ports bind to localhost.


## Related documents

- [ARCHITECTURE](ARCHITECTURE.md)
- [BUILD-VALIDATION](BUILD-VALIDATION.md)
- [OBSERVABILITY-VALIDATION](OBSERVABILITY-VALIDATION.md)
