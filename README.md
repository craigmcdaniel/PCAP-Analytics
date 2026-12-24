# OSIRIS — PCAP Analytics

**Observational System for Indexed Reconstruction of Internet Sessions.**

Formerly THOTH PCAP Analytics; derived from THOTH Weather.

**Persistent evidence. Ephemeral infrastructure. On-demand intelligence.**

*A [DERP (Derived Entropic Rememory Protocol)](https://github.com/craigmcdaniel/Derived-Entropic-Rememory-Protocol) research project, developed using an evidence-driven, cross-session AI-assisted engineering methodology.*

## What if...

What if enterprise-style network analytics were accessible without an enterprise-sized infrastructure?

What if an individual could spin up an analytical environment in seconds, investigate network activity, preserve the evidence, and release the computational resources when finished — without a dedicated operations team?

OSIRIS explores that proposition through containerized processing, destination-independent datasets and multi-resolution investigation with original packet-level traceability.

## The OSIRIS philosophy

**Instantiate → Ingest → Investigate → Preserve → Terminate → Reconstitute**

The infrastructure should be disposable. The evidence should not be.

### Barely Sufficient Observability

OSIRIS is built around the principle of barely sufficient observability. Collect the minimum evidence necessary to answer a specific question, process it on demand, and increase the depth of analysis only when the evidence warrants it.

Paired with Serenity, OSIRIS provides a reproducible path from captured traffic to an interpretable report, with the ability to drill down to individual packets.

For targeted investigations, this approach reduces the need for continuous SIEM ingestion, indexing, and retention. Infrastructure can run for as long as the investigation requires. Analysis remains limited to the evidence captured.

**Capture enough. Analyze what matters. Dig deeper when warranted.**

OSIRIS transforms offline packet captures into structured, correlated analytical datasets. Explore activity at capture, second, HTTP transaction and frame resolution, then return to Wireshark to examine the original evidence. The analytical engine is independent of its visualization and storage consumers. Raw captures stay local.

Deterministic exports, repeatable indexing and original frame provenance have been empirically validated. Startup and shutdown in seconds, portable deployment and complete investigation restoration are design goals awaiting lifecycle benchmarks.

## From 37,858 packets to two original frames

The following screenshots document a working investigation using real CodeProject.AI (CPAI) traffic on December 5, 2026.

### 1. Observe network activity

Compare packet counts and byte activity across three captures, then select a second of interest.

![Temporal overview of three captures](docs/screenshots/04-temporal-overview.png)

### 2. Investigate individual transactions

The selected second contains **43 HTTP transactions**, with a mean observed latency of **12.303 ms**. The dashboard retains the original timestamps and request/response frame references.

![HTTP transaction analysis for one second](docs/screenshots/05-http-bucket-analysis.png)

### 3. Isolate one transaction

Select an individual latency observation to narrow the view to a single transaction: **12.017 ms**, request frame **17168**, response frame **17171**.

![Single HTTP transaction](docs/screenshots/06-single-transaction.png)

### 4. Return to the original packet evidence

Open the original, SHA-256-verified capture in Wireshark. Filter for the identified frames:

```wireshark
frame.number == 17168 || frame.number == 17171
```

![Wireshark verification of original request and response frames](docs/screenshots/08-wireshark-verification.png)

The original frame timestamps differ by **12.017 ms**, matching OSIRIS. The screenshot is cropped and local network identifiers are redacted; packet payloads are not published.

### Frame-level investigation

A separate frame-evidence view supports inherited capture and time filters. In another selection from the same capture, a 40 ms window exposes four frames representing two HTTP request/response pairs. Direct single-transaction-to-frame dashboard correlation remains a refinement; the Wireshark verification above uses the original frame references.

![Frame evidence within a 40 millisecond interval](docs/screenshots/07-frame-evidence-40ms.png)

## Operational observability

Grafana and Prometheus monitor processor availability, ingestion jobs, processing time, throughput and protocol distribution independently of the investigative interface.

![Grafana processor operations](docs/screenshots/02-grafana-operations.png)

## Runtime lifecycle

The reference deployment runs four core services under Docker Compose: the processor, DuckDB historical API, Prometheus and Grafana. Elasticsearch and Kibana provide an optional extended investigative layer.

![Docker Desktop lifecycle controls for the OSIRIS core stack (original THOTH PCAP runtime identifiers)](docs/screenshots/deployment/01-docker-desktop-lifecycle.png)

Docker Desktop provides start, stop and rebuild controls. Capture data and normalized outputs live outside the containers; complete teardown and restoration still require a reproducibility test.

[Deployment and resource evidence](docs/screenshots/deployment/) · [Kibana dashboard catalog](docs/screenshots/03-kibana-dashboard-catalog.png) · [Discover and ES|QL investigations](docs/screenshots/discover/)

## Architecture

```text
PCAP / PCAPNG
    |
    v
TShark + OSIRIS processor
    |
    +-- normalized packet JSONL
    +-- one-second aggregates
    +-- TCP conversations
    +-- HTTP transactions
    +-- capture manifest and provenance
    |
    +-- DuckDB historical API --> Grafana
    +-- Elasticsearch export --> Kibana
    +-- original frame references --> Wireshark

Processor metrics --> Prometheus --> Grafana
```

The structured outputs do not require Elasticsearch or Grafana to be running. The existing processor uses a local HTTP ingestion endpoint; a standalone command-line entry point and portable offline HTML report are proposed, not yet implemented.

## Relationship to temporal evidence acquisition

OSIRIS owns packet ingestion, normalization and packet-to-frame reconstruction. TMI (Temporal Memory Index) is a separate research appliance for optional acquisition of temporally related evidence from other sources. Forward and reverse discovery are proposed, not implemented OSIRIS integrations. OSIRIS does not require TMI or a live observability backend to process captures. A future integration should exchange versioned anchor and evidence manifests rather than grant OSIRIS access to the Docker socket.

## Empirical validation

| Metric | Result |
| --- | ---: |
| Real CPAI captures | 3 |
| Original packets | 48,908 |
| Frame bytes | 47,420,189 |
| Occupied one-second buckets | 235 |
| Matched HTTP transactions (container dissector) | 1,747 |
| HTTP-referenced frame documents | 3,494 |
| Largest capture | 37,858 packets |
| New frame documents on import replay | 0 |

The three capture exports have deterministic document identifiers and retained source hashes. One cross-version HTTP correlation discrepancy is documented; an HTTP 200 response alone does not establish application-level detection correctness.

## Development and deployment status

This is a validated research proof of concept, not a turnkey production release.

- Core Dockerfiles, Compose configuration, Grafana provisioning and tests are included.
- The core stack runs on INFINITY using WSL2 / Docker Desktop; Elasticsearch and Kibana run separately on CHARON in the reference environment.
- The ingestion limit is currently 50 MB (50,000,000 bytes).
- Dedicated indexing identity and local frame evidence API have been tested. Persistent credential binding, portable end-to-end provisioning, exact dependency pinning, concurrency/boundary testing and Zeek integration remain open.
- Some empirical scripts are fixture-specific and use local paths. Do not run the legacy installer.
- Raw PCAPs, bulk data and secrets remain outside Git. No raw payloads are included in the published screenshot walkthrough.

Local development source: `G:\Projects\PCAP-Analytics`; bulk storage: `H:\PCAP-Analytics`. These are reference-environment paths, not portable defaults. Originally derived from THOTH Weather (upstream commit `9fba59f`).

## Development provenance

> The human asked for packet analytics. The AI was given a terminal. Things escalated. Human supervision remains enabled.

OSIRIS is also an experiment in human-directed, AI-assisted software engineering. According to the project author, all application coding was performed through Remote Desktop Commander, with ChatGPT assisting remotely across the development environment. The manual execution exception was Elasticsearch/Kibana Dev Tools Console configuration, where the author submitted requests supplied by the assistant because authenticated remote console automation had not yet been established. Human direction, visual inspection and acceptance decisions remained integral to development.

The Rememory Protocol methodology uses Git as the authoritative engineering record, persistent research artifacts, empirical validation, cross-session handoffs and evidence reconciliation before work resumes. DERP is a development methodology, not an OSIRIS runtime dependency.

## Naming and compatibility

OSIRIS is the project identity adopted on December 5, 2026. Existing Compose project and image names, dashboard UIDs, datasource UIDs, metric names, Elasticsearch indices, local storage paths and historical screenshots retain their original identifiers. This avoids accidental deployment duplication, orphaned volumes or broken evidence links. The GitHub repository path and branch are unchanged in this checkpoint. The inherited weather installer and release version are historical migration inputs, not an OSIRIS release.

## Technical documentation

- [OSIRIS naming decision and compatibility inventory](docs/OSIRIS-IDENTITY.md)

- [Phase II empirical validation](docs/PHASE-II-EMPIRICAL-VALIDATION.md)
- [Temporal analytics milestone](docs/KIBANA-TEMPORAL-MILESTONE.md)
- [Elasticsearch seconds validation](docs/ELASTIC-SECONDS-VALIDATION.md)
- [HTTP and TCP drill-down validation](docs/DRILLDOWN-EXPORT-VALIDATION.md)
- [Frame evidence validation](docs/FRAME-EVIDENCE-VALIDATION.md)
- [Session handoff](docs/SESSION-HANDOFF-2026-12-05.md)
