# OSIRIS roadmap

1. Documentation and migration inventory: review scope and decisions.
2. Offline processing: validate fixture parsing and deterministic normalized output.
3. Upload and job lifecycle: enforce size, validate format, handle failures and isolate processing.
4. Observability: aggregate metrics and Grafana panels; validate historical time semantics.
5. Packaging: remove legacy weather references, adapt installer and lifecycle scripts, verify checksums and clean installation.
6. Optional Elastic and AI consumer integration: compare representations without making either a core dependency.

7. Optional TMI integration: exchange versioned capture anchors and evidence bundles without introducing a mandatory runtime dependency. Reverse temporal discovery remains a TMI responsibility.

Each phase requires passing relevant tests before promotion.
