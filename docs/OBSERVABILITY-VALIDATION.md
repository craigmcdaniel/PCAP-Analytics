---
id: OSIRIS-OBSERVABILITY-VALIDATION-001
project: OSIRIS
type: validation
created: 2026-12-05
---

# Observability validation
2026-12-05. Compose started all three loopback-bound services. Grafana authenticated API returned thoth-pcap with 11 panels. Prometheus query returned up=1, completed=1, packets=3, frame bytes=126, ARP=2, UDP=1. Synthetic API assertions passed (d289e99a-6158-46b9-a727-0f46fbf9e4cb), duration 0.545170944 s. Raw CPAI captures untouched. Fixed acquisition manifest suffix collision. Metrics are process-lifetime counters and last-job gauges, not historical packet timestamps. CPU/RAM dashboard instrumentation, historical timeline, visual browser inspection and real workload validation pending. Startup CPU snapshot is not a benchmark. Local generated admin password in ignored .env. Generator script is a one-time migration, not idempotent.


## Related documents

- [COMPOSE-VALIDATION](COMPOSE-VALIDATION.md)
- [API-VALIDATION](API-VALIDATION.md)
- [HISTORICAL-GRAFANA-VALIDATION](HISTORICAL-GRAFANA-VALIDATION.md)
