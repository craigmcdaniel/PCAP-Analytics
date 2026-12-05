# Session handoff — 2026-12-05

## Reconcile before execution
Private repository craigmcdaniel/PCAP-Analytics, branch pcap-scaffold. Prior checkpoint 0d87e93671ddac95fbed76fa551484ad3d252dec matched local and remote; working tree clean. Read README, docs/FIRST-CPAI-VALIDATION.md, docs/HISTORICAL-GRAFANA-VALIDATION.md, docs/ROADMAP.md and recent git log before choosing next action. Git evidence supersedes stale conversational summaries.

## Verified state
- INFINITY: G:/Projects/PCAP-Analytics; bulk data H:/PCAP-Analytics. Processor, historical DuckDB API, Prometheus and Grafana containers running. Host endpoints loopback 9190, 9091, 3001 respectively (historical service internal). No raw captures or credentials in Git.
- First real CPAI capture already validated: 4599 packets, 162 matched HTTP pairs, mean 13.607 ms, p95 18.909 ms; Grafana historical query independently confirmed 4599 packets. See first validation document for evidence. HTTP 200 is not detection ground truth.
- All three original capture SHA256 values independently rechecked against acquisition manifests today: PASS. Fixture IDs and sizes: cpai-5000-a16759ab-87db-4cbc-8931-8e390f0951a7 (4467972 bytes); cpai-25000-0c550c1f-bf2b-4e59-88af-f785e3d9d2df (6317240); cpai-49000-9c5eb91f-c593-4d68-acd0-6731feea4b17 (38290668). All under 50 MB. Raw captures may contain private image payloads; keep local.
- CHARON rebooted 05:48:59 local; available RAM recovered from 5.89 to 15.56 GiB. Frigate-NVR and THOTH VMs running. Blue Iris and Frigate recovery user-reported. DC execution restored after user re-bootstrap; unattended startup not verified.
- CHARON WSL Ubuntu: observation-elasticsearch and observation-kibana 9.5.6 running, NeoLink running. Elasticsearch live container cap 2 GiB, swap disabled; Xms=Xmx=1 GiB verified by jcmd after restart. External heap config copy /opt/observation/config/99-observation-heap.options; not yet wired into recreation. Kibana cap 2 GiB. ES HTTP 401 verified locally; authenticated cluster health, Kibana endpoint and cross-host connectivity still need verification. No credentials recorded here.

## Next phase
1. Inspect existing manifests/results to avoid duplicate ingestion. Process remaining two fixtures, independently validate hashes, packet counts, timestamps, HTTP pairs and historical Grafana queries. Record resource measurements and limitations.
2. Verify intended Elasticsearch target, authenticated connectivity and Kibana health before indexing normalized records. Do not expose services or transfer raw captures by default. Use deterministic IDs and preserve original timestamps.
3. Correlate CPAI, Frigate and Blue Iris ground truth later; do not infer positive detections from HTTP status alone. Loki context and Kibana drill-down remain planned.
4. Save scripts before execution, document observed versus inferred results, commit and verify remote SHA. Keep Monday interview demo reproducible with local fallback.

## Deferred maintenance
DC unattended service/startup for CHARON and INFINITY; durable Elastic deployment wiring; GPU-P/shared RAM retention hypothesis (not established); boundary/concurrency tests and dashboard threshold cleanup as applicable after checking current code.

## Message to next session
Hi, future me. Check the repository first. Reconcile evidence, then resume; repetition is not verification.
