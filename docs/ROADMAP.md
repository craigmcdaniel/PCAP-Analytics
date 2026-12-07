---
id: OSIRIS-ROADMAP-001
project: OSIRIS
type: roadmap
created: 2026-12-05
---

# OSIRIS roadmap

1. Documentation and migration inventory: review scope and decisions.
2. Offline processing: validate fixture parsing and deterministic normalized output.
3. Upload and job lifecycle: enforce size, validate format, handle failures and isolate processing.
4. Observability: aggregate metrics and Grafana panels; validate historical time semantics.
5. Packaging: remove legacy weather references, adapt installer and lifecycle scripts, verify checksums and clean installation.
6. Optional Elastic and AI consumer integration: compare representations without making either a core dependency.

7. Optional TMI integration: exchange versioned capture anchors and evidence bundles without introducing a mandatory runtime dependency. Reverse temporal discovery remains a TMI responsibility.

Each phase requires passing relevant tests before promotion.


## Phase III — Analyst Triage Interface (proposed)

**Status:** Backlog; design only. Preserve the existing ingestion engine and validated evidence workflows. This is an extension of roadmap items 3–5, not a replacement for the existing numbered milestones.

**Analyst workflow:** Drag a local PCAP or PCAPNG into a minimal browser dropzone, select Analyze, observe job progress, then open a capture-filtered investigation view or report.

- Keep the interface separate from OSIRIS normalization, provenance and historical indexing. Prefer a small FastAPI-served HTML interface using vanilla JavaScript or HTMX; assess the current ingestion API before choosing routes.
- Stream uploads to bounded local staging storage; validate capture format, compute SHA-256, assign a stable capture identity and queue the analysis. Do not trust filenames or extensions alone.
- Separate upload and processing lifecycles. Provide explicit queued, running, complete, failed and cancelled states; enforce disk, CPU, memory, concurrency and execution-time limits. Preserve the existing 50 MB ceiling until larger captures are validated under controlled resource budgets.
- Keep raw captures and payloads local by default. Isolate capture processing; do not grant the UI container access to the Docker socket. Reuse existing deterministic indexing and avoid duplicate ingestion.
- On success, provide capture-specific Grafana/Kibana links with time-range and capture identity filters. Evaluate a self-contained offline HTML report as an optional output that does not require either dashboard service.
- Optional local inbox or desktop shortcut can feed the same job interface. Emit explicit activity events for a separate output adapter (such as Commander Activity Light); never make RGB hardware a dependency.

**Acceptance gates:** A supported capture completes through the dropzone and produces the same validated packet counts, HTTP results and source-frame provenance as the existing pipeline. Duplicate, malformed, oversized, cancelled and failed jobs have bounded, understandable outcomes. No unintended raw-capture exposure. Measure peak resources and verify large-file limits before lifting the current ceiling.

No implementation, deployment or changes to the running stack are authorized by this roadmap entry.

## Competitive benchmark — commercial feasibility (proposed)

**Status:** Deferred; research only. Compare OSIRIS against A-Packets and PcapAI using the same independently validated synthetic PCAP fixture. Verify current service limits, pricing, privacy and retention terms before any upload. Use only synthetic data approved for external/public disclosure; never upload existing home-lab camera captures, credentials, personal information or customer traffic.

- Establish ground truth with local TShark/Wireshark, including fixture SHA-256, packet counts, HTTP request/response pairing, latency and source frame references.
- Compare accuracy, protocol coverage, temporal resolution, original-frame traceability, processing time, analyst workflow, reports and automated interpretation. Mark unavailable capabilities rather than guessing.
- Record reproducible results, service versions or observation dates, costs and limitations. Identify both competitor advantages and potential OSIRIS differentiators; convert observed gaps into backlog items.
- Evaluate willingness to pay separately from technical capability; benchmark results do not establish market demand.

No external uploads, subscriptions, purchases or implementation are authorized by this note.


## Related documents

- [PROJECT-CHARTER](PROJECT-CHARTER.md)
- [DECISIONS](DECISIONS.md)
- [TEST-PLAN](TEST-PLAN.md)
