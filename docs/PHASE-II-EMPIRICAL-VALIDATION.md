---
id: OSIRIS-PHASE-II-EMPIRICAL-VALIDATION-001
project: OSIRIS
type: validation
created: 2026-12-05
---

# Phase II empirical validation — 2026-12-05

Base checkpoint 5202a41d9541cced9d25ff343770129e6bf01b79 verified local/remote, clean before work. All three devices online; THOTH Node-RED container healthy, LAN HTTP 200, zero restarts (flows not tested).

## Results
All three fixture hashes checked against acquisition manifests; stored hashes checked by validation script for 25000 and 49000; 5000 previously verified. Existing ingestion found by hash; no duplicate upload on retry.

| Fixture | Ingestion UUID | Bytes | Packets | Matched HTTP (container/native) | Buckets | Processing s |
|---|---|---:|---:|---:|---:|---:|
| 5000 | 6702ca44-5fc1-4b83-b3fb-e98f3e7c8ffc | 4467972 | 4599 | 162 / prior validation | 59 | 1.087384 |
| 25000 | 9f2844c8-2bac-44c4-b880-88fb48238c2b | 6317240 | 6451 | 256 / 256 | 65 | 1.700490 |
| 49000 | fb11ad1c-7bcb-460b-baef-bbbc373afb3c | 38290668 | 37858 | 1329 / 1328 | 111 | 6.031115 |

25000: 6098703 frame bytes; epochs 1796463588.589259000 to 1796463703.051564000; native mean 16.62653125 ms, p95 21.425 ms; zero unmatched. SHA256 A28C1DAC91F4920BA43FA018C0D7C6405D91CE5CD119AFDB23F323D96D103825.
49000: 37009620 frame bytes; epochs 1796463703.544042000 to 1796463823.160890000; SHA256 2D349871906555F1F55E75501117A3DEB0BD7B4DD18A8690DD704ED4D4FE0711. Native and container agree on packet/byte/time bounds. Native TShark 4.4.8 leaves response frame 4736 without request reference; container 4.6.9 associates it with request frame 4726. Native reports one unmatched response; container zero. Version difference observed, causality not proven. Preserve discrepancy as failed strict HTTP parity, not ground truth. No payload inspected or committed.

Authenticated Grafana packet panel query passed all three fixtures (59/65/111 points, 4599/6451/37858 packets). Historical DuckDB API directly confirmed 25000 and 49000 packet and byte totals. Browser rendering and variable interpolation not tested. Total 48908 packets across three fixtures. HTTP 200 does not prove detection.

Post-run Docker stats snapshot (not peak): processor 66.53 MiB / 2 GiB, historical 25.9 MiB / 512 MiB, Grafana 260.3 MiB / 15.18 GiB; CPU 0.11%, 0.01%, 0.78% respectively.

## Scripts and limitations
scripts/validate-empirical.ps1 saved before execution; first run failed on PowerShell JSON array enumeration, corrected and resumed by hash. Strict script stops on HTTP parity mismatch and therefore does not reach the 5000 iteration or write final summary. 49000 historical totals verified separately. scripts/validate-empirical-grafana.ps1 saved before execution, passed all three fixtures; uses existing local Grafana container authentication without printing credentials. No raw captures or normalized records in Git. No peak resource sampling. Elastic/Kibana authentication and indexing not performed in this step.

Next: reconcile cross-version HTTP reference behavior, then complete strict rerun; verify authenticated Elastic/Kibana health before optional indexing. Keep local Grafana demo independent of Elastic.

## Follow-up: dashboard semantics and dissector provenance
At checkpoint 962420c, native 4.4.8 flagged frame 4726 out-of-order; container 4.6.9 flagged retransmission and linked response 4736 with HTTP time 19.189 ms. Cause and ground truth remain unresolved. Record dissector version/configuration with future derived data. Operations dashboard now uses fixed blue for workload measures, health thresholds for availability/failures, explicit processor-start counter scope and processing-throughput labels. Throughput queries suppress zero-duration results. Container bind-mounted dashboard verified; user confirmed blue browser rendering. No processor restart or re-ingestion. Authenticated dashboard API follow-up was blocked by tool safety checks; full historical browser rendering remains unverified.


## Related documents

- [FIRST-CPAI-VALIDATION](FIRST-CPAI-VALIDATION.md)
- [KIBANA-TEMPORAL-MILESTONE](KIBANA-TEMPORAL-MILESTONE.md)
- [TEST-PLAN](TEST-PLAN.md)
