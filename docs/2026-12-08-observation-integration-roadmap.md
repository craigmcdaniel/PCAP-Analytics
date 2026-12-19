# OSIRIS — Observation integration roadmap
Date: 2026-12-08. Proposed, not deployed.

## Decision
Extend the existing processor.example Docker Compose deployment (processor, DuckDB historical API, Prometheus, Grafana) with optional Elasticsearch and Kibana services on the same Compose network. Retain the independent analytical processor and destination-independent exports. Elasticsearch indexes remain rebuildable; preserve raw capture provenance and normalized output outside containers.

## Deployment prerequisites
- Inventory current Compose definitions, DuckDB persistence, indexer configuration, saved objects and version compatibility.
- Relocate Docker Desktop storage from C: to suitable G: or H: storage before expansion; current Docker data VHDX is 18.488 GiB and C: has 58.45 GiB free. Host commit was approximately 83% at the diagnostic snapshot; do not reduce pagefile or assume physical RAM alone determines capacity.
- Bound Elasticsearch heap and total container memory; benchmark alongside CPAI and existing workloads.
- Export and verify Kibana saved objects, index templates and security configuration without committing secrets.
- Validate deterministic index replay, evidence traceability, dashboard restoration and container lifecycle. Retire service.example's existing Elastic deployment only after validated cutover and rollback readiness.

## Unified operations interface
Home Assistant is proposed as a read-only wallboard and separate authenticated operator dashboard. Dagu owns workflow execution; existing Prometheus/Grafana and Elasticsearch/Kibana retain their specialized roles. Display freshness, run status and evidence references rather than optimistic health indicators. No Home Assistant deployment or Elastic migration performed.

See the [Observation — Unified Operations Console roadmap](https://github.com/craigmcdaniel/observation-elastic/blob/main/docs/2026-12-08-unified-operations-console.md) for cross-system architecture, today's diagnostics, and milestones.

## Acceptance
A clean Compose deployment can be recreated without losing durable evidence; replayed index documents preserve identifiers and packet provenance; dashboards restore correctly; memory/storage baselines and rollback are documented. Operator integration remains optional and must not become a dependency of offline PCAP analysis.
