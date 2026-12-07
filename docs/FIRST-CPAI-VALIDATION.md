---
id: OSIRIS-FIRST-CPAI-VALIDATION-001
project: OSIRIS
type: validation
created: 2026-12-05
---

# First CPAI capture validation
2026-12-05. Source 4467972 bytes, SHA256 137ea560915c9593a747e791587a52e1287c795ef0e3b2ca7390092e12487ffd. Ingestion ID 6702ca44-5fc1-4b83-b3fb-e98f3e7c8ffc. Processing 1.087384s. Native capinfos independently confirmed 4599 packets and capture bounds; original and ingested hashes matched. Frame bytes 4311866; 59 occupied one-second buckets; peak 202 packets/s and 196829 frame bytes/s. First/last epoch 1796463487.631979000 / 1796463578.158052000. One TCP stream; 162 matched HTTP pairs, zero unmatched, all status 200. Observed latency min/mean/p95 nearest rank/max ms 11.110/13.607/18.909/23.564. HTTP status does not prove positive detection. Grafana query API independently returned 59 points totaling 4599 packets. Sparse gaps are not zero-filled. Raw PCAP contains potential private payload; keep local. THOTH ingestion and Elasticsearch indexing pending, target and authentication must be verified before transfer. No raw capture or normalized records committed.


## Related documents

- [PROCESSOR-VALIDATION](PROCESSOR-VALIDATION.md)
- [PHASE-II-EMPIRICAL-VALIDATION](PHASE-II-EMPIRICAL-VALIDATION.md)
- [TEMPORAL-AGGREGATION](TEMPORAL-AGGREGATION.md)
