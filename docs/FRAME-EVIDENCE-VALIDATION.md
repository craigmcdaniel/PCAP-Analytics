---
id: OSIRIS-FRAME-EVIDENCE-VALIDATION-001
project: OSIRIS
type: validation
created: 2026-12-05
---

# Frame evidence resolver — 2026-12-05

Base checkpoint 8a1734e48b72349e4d3edad203cc99ec38f9d673. Implemented read-only normalized frame metadata lookup in processor/evidence.py. Inputs: capture UUID and 1–64 distinct positive integer frame references. Requires complete manifest, matching capture identity and unique requested frame records. Returns allowlisted metadata and manifest source SHA-256; does not rehash the original PCAP or expose payloads or endpoint addresses.

Empirical fixture fb11ad1c-7bcb-460b-baef-bbbc373afb3c, frames 16444 and 16447 (HTTP dashboard screenshot): POST, response 200, TCP stream 0, response request reference 16444. Reconstructed Decimal latency 12.091000000 ms, exact displayed match. Manifest hash matched previously validated acquisition hash. Observed two-frame lookup 239.36 ms on INFINITY (one measurement, not a benchmark). Six negative cases passed: zero frame, empty selection, boolean frame, over-limit selection, invalid UUID and missing frame. Both Python files compiled. Test: scripts/validate-frame-evidence.py.

No service integration, endpoint exposure, container rebuild or restart performed. Next: authenticated or local-only evidence API design, test integration separately from live ingestion, preserve capture and frame provenance. Current resolver scans the normalized JSONL once per lookup; indexing or caching can follow if measured workload warrants it. Migrated Elasticsearch replay remains outstanding.

## Local HTTP adapter acceptance
Added processor/evidence_api.py and scripts/validate-evidence-api.py. Separate standard-library HTTPServer binds exclusively to IPv4 loopback, defaults to 9192 when launched explicitly, and takes an explicit data root. Test used an ephemeral loopback port; health and exact frame pair 16444/16447 returned expected metadata, source hash and Decimal latency 12.091000000 ms. Ten negative HTTP cases passed: absent/zero/duplicate/over-limit frame selection, missing frame, malformed UUID, unknown route, invalid Host, cross-origin request and POST. JSON responses are noncacheable. Both files compiled, test listener shut down, exit code 0. No endpoint permanently deployed, no changes to live processor, no firewall changes. Loopback and Host/Origin checks are not user authentication; do not expose this adapter over LAN or through a reverse proxy without appropriate authentication, authorization and resource controls. Kibana integration remains pending.

## Indexed frame metadata export checkpoint
Rather than exposing the local HTTP adapter to the network, prepare an authenticated Kibana-facing frame metadata index via the existing export/SMB/import pattern. Export includes only normalized request/response frames referenced by the three HTTP fixtures: 3494 unique records (324, 512, 2658 per capture), deterministic capture UUID/frame-number IDs, original frame timestamp and transaction request bucket (response-only uses response time). Selected bucket 1796463780 contains 86 frames associated with 43 HTTP transactions; known pair 16444/16447 resolves to 12.091 ms. No raw payloads or endpoint addresses exported. Two export executions produced identical 2154442-byte NDJSON SHA256 65cf53adb74448deee069cab92ad1ad8d929bd3b4eed747b9ea58b604574c07f. CHARON F:/Observation copy hash matched. Exporter and importer compiled. Importer proposes strict mapping with bucket_epoch alias for transaction_bucket_epoch; live alias count, replay, index creation and browser validation remain pending. No authenticated import attempted in this increment because previous migrated replay was blocked and persistent authorized credential binding remains unresolved. No new listener, firewall change or service restart. Draft Console recipe scripts/kibana-frame-evidence-console.txt is conditional on successful import. Time filter uses original frame timestamp and may exclude cross-boundary response frames at the global window edge; validate before claiming complete arbitrary-window correlation. Frame export is fixture-specific and covers HTTP-referenced frames only, not every packet.

## Live frame index acceptance
CHARON staged export SHA256 reconfirmed, then dedicated PCAP indexing identity executed the frame importer successfully. Run 1 created 3494 documents; run 2 created zero; both runs confirmed 3494 total and 86 for capture fb11ad1c-7bcb-460b-baef-bbbc373afb3c, epoch 1796463780, using both transaction_bucket_epoch and bucket_epoch alias. Strict mapping checked. Exit code 0, total observed runtime 3.31 seconds. Existing indices and services were not modified by this importer. Persistent credential binding remains unverified. Kibana frame view and dashboard rendering remain pending; the migrated HTTP ingestion replay remains separate and unverified.

## Kibana object creation accepted
User returned successful data view and dashboard API responses. Space es-space; view thoth-pcap-frames-v1, @timestamp date_nanos; bucket_epoch alias exposed as searchable/aggregatable long. Dashboard THOTH - Frame Evidence ID 1d720734-5927-4544-9f55-8de9f3d70a02; metric panel 96864fa1-29eb-4959-8738-46c650df2e19; Discover panel cc904f58-5fe1-42c3-9132-4c1e130b199d. Auto apply filters true, metric ignore_global_filters false, table documents mode. Object creation confirmed, browser rendering and HTTP-to-frame navigation not yet validated. Next: retrieve current HTTP dashboard before full-state PUT and add a links panel preserving existing panel IDs and time/filter inheritance. Initial navigation is bucket-level, not a single transaction drilldown.

## HTTP-to-frame navigation acceptance
User confirmed the HTTP dashboard's new View Original Frames link works after applying the saved PUT recipe. The accepted workflow is temporal overview -> HTTP transaction analysis -> HTTP-referenced frame evidence, with capture/bucket filters and time range configured for inheritance. Prior programmatic acceptance established 43 HTTP transactions and 86 referenced frames for the known bucket. User confirmed navigation in browser; no new screenshot or numerical browser output supplied for this increment. Existing HTTP panel IDs preserved in the provisioning recipe. Single-transaction selection remains pending; do not interpret bucket-level navigation as transaction-specific retrieval. No new ports or service restarts.


## Related documents

- [HTTP-TRANSACTIONS](HTTP-TRANSACTIONS.md)
- [DRILLDOWN-EXPORT-VALIDATION](DRILLDOWN-EXPORT-VALIDATION.md)
