---
id: OSIRIS-DRILLDOWN-EXPORT-VALIDATION-001
project: OSIRIS
type: validation
created: 2026-12-05
---

# Drill-down export checkpoint

Fixture-specific exporter and importer prepared for TCP conversations and HTTP transactions. Both scripts compile. Two export runs returned identical SHA-256 values and counts. Destination hashes independently matched on CHARON F:/Observation. TCP: 3 documents, 1602 bytes, SHA-256 9d4b9c8d51d165ca58508f7c74338ca63c2f376821db820ef9a436ddac351342. HTTP: 1747 documents, 1100296 bytes, SHA-256 5b53b083cf7d71174c04997fe53a6599fc9b0703f96602a7b9a14f1ab1d8d788.

TCP directional packet/byte totals agree with manifests. HTTP status counts agree with manifests; known native parity exception flagged. Capture UUID and stream number are composite correlation keys. Export omits endpoint addresses and raw payloads. The TCP start/end interval must be queried for overlap; HTTP event timestamp uses request time or response time if request absent. Dissector version is fixture-specific. Strict mapping and replay checks are prepared but live import not verified. Dedicated indexing identity is provisioned; authorized local credential binding remains pending. Do not assume new indices exist. Existing temporal index unchanged.

## Live import acceptance — 2026-12-05
CHARON remote execution using the dedicated thoth-pcap-indexer identity succeeded, exit code 0, runtime 5.90 seconds. This supersedes the pending import status above. Both strict mappings verified. TCP first import created 3 documents; replay created zero. HTTP first import created 1747 documents; replay created zero. Both search aggregations retained the original counts. TCP directional packets 16516 + 32392 = 48908; directional frame bytes 2929900 + 44490289 = 47420189. HTTP fixture counts 162, 256 and 1329; all matched according to container dissector; one native parity exception preserved. Mean observed HTTP latency 14.017668002289641 ms. No persistent credential binding verified. Kibana data views, dashboard drill-down and browser-level correlation remain pending. Existing temporal index was not modified by this importer.

## Second-level correlation acceptance
User provisioned three dashboards in Kibana es-space. Temporal overview 261540f3-8baa-4de6-a6fe-7a56c83e4739, TCP 18afce1c-af0f-473b-890f-0984ad29bae1, HTTP 7f527316-30a0-4745-b643-819ed9ce623c. Browser rendered both temporal charts after resetting global query and selecting 09:35–09:45 UTC. Initial timestamp equality drilldown returned zero because HTTP timestamps are fractional seconds. Capture-only navigation returned 1329 and mean 13.565 ms. User added HTTP bucket_epoch long mapping and populated via update-by-query. Discover verified 35 transactions at epoch 1796463782. Updated source dashboard selects bucket_epoch and capture_id; browser drilldown at 1796463780 returned 43 transactions, mean 12.303 ms and preserved historical time range. No manual filter removal. TCP interval overlap, readable epoch axis, HTTP detail panels, Discover warning investigation and persistent credential binding remain open.
Exporter and importer now persist bucket_epoch, validate both selected bucket counts and all 1747 populated records. New HTTP export 1149212 bytes SHA256 a4ef3b7a7cad47893a37755b78f80a67a0e47e0e884fa5405b96fe1f87527ec2; CHARON copy hash matched. Local counts and compilation passed; authenticated replay not executed because remote execution rejected the request. Do not claim replay acceptance for migrated schema yet. Existing temporal data untouched. See scripts/kibana-drilldown-console.txt for accepted migration and dashboard configuration recipe.

## HTTP investigation dashboard acceptance
User-deployed HTTP dashboard update retained existing dashboard ID and metrics, added temporal-axis individual latency chart and inline Discover document table. User screenshot confirms 43 documents with inherited bucket_epoch 1796463780 and capture UUID, subsecond latency plot, original frame references, HTTP method/status, TCP stream, dissector version and native parity flag. Browser validation of detailed dashboard passed; raw frame retrieval not implemented. Screenshot evidence summarized, not committed. Exact provisioning request appended to scripts/kibana-drilldown-console.txt. Migrated authenticated replay remains outstanding.


## Related documents

- [HTTP-TRANSACTIONS](HTTP-TRANSACTIONS.md)
- [TCP-CONVERSATIONS](TCP-CONVERSATIONS.md)
- [FRAME-EVIDENCE-VALIDATION](FRAME-EVIDENCE-VALIDATION.md)
