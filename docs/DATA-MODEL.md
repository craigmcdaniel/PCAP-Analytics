---
id: OSIRIS-DATA-MODEL-001
project: OSIRIS
type: design
created: 2026-12-05
---

# Data model

Proposed capture manifest: capture_id (SHA-256), original filename, byte count, ingestion UTC timestamp, parser version, configuration hash, status and output hashes. Event records: capture_id, frame index, original timestamp as integer epoch nanoseconds where available, captured length, wire length, protocol and optional endpoint metadata. Preserve source precision and distinguish missing fields from zero. Store event time separately from processing time. Aggregate by explicit time window; do not use packet identifiers as Prometheus labels. Retain raw captures outside Git; avoid payload export by default.

## One-second historical buckets
See [Temporal aggregation](TEMPORAL-AGGREGATION.md) for schema and validation.

## TCP conversations
See [TCP conversations](TCP-CONVERSATIONS.md).

## HTTP transactions
See [HTTP transactions](HTTP-TRANSACTIONS.md).


## Related documents

- [ARCHITECTURE](ARCHITECTURE.md)
- [PROCESSOR-VALIDATION](PROCESSOR-VALIDATION.md)
