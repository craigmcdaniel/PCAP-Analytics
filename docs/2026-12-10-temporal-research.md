# Temporal evaluation backlog — 2026-12-10

Status: proposed; no deployment authorized or performed.

## Motivation
Evaluate durable application coordination for OSIRIS/SERENITY above the existing Dagu service lifecycle. Keep Dagu responsible for local infrastructure, Node-RED for integration, Grafana for observation, and Git for configuration provenance.

## Source findings
- Temporal provides local SDK quickstarts including Python and .NET, plus Nexus examples for cross-namespace application integration.
- The documentation MCP endpoint (https://temporal.mcp.kapa.ai) requires OAuth authentication. Documentation is also available as Markdown without an MCP connection.
- The operational MCP (https://github.com/temporalio/temporal-mcp) is read-only and pre-release, not production-ready. It exposes execution state, history and task queue observations.
- Developer, Ops and Serverless skills are documented for coding agents; Ops and Serverless are public previews.

## Proposed experiment
Use a local development instance and synthetic analytical jobs only. Compare a Python Temporal workflow with the existing Dagu-only lifecycle. Keep service ownership and cleanup in Dagu; use explicit, idempotent activity boundaries and bounded retries. Do not expose arbitrary command execution or raw capture contents through MCP.

Acceptance criteria:
1. Record idle and active CPU, RAM, disk and startup overhead.
2. Demonstrate worker interruption and recovery without duplicate result publication.
3. Verify lifecycle cleanup on success, failure and cancellation; test concurrent requests and shared service ownership.
4. Correlate workflow/run IDs and UTC timestamps with Dagu logs, Git revision and dataset manifest IDs for TMI provenance.
5. Evaluate read-only MCP visibility with sanitized metadata and restricted access.
6. Compare against Dagu alone and a simple queue; adopt only if durability benefits justify overhead.

No cloud spend, production installation, or MCP authentication in this phase. Active-ingestion shutdown remains a separate outstanding validation item.

## References
- https://docs.temporal.io/quickstarts
- https://docs.temporal.io/with-ai
- https://github.com/temporalio/temporal-mcp

Sources reviewed 2026-12-10. Proposed integration and acceptance criteria are design hypotheses, not measured results.
