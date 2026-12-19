# GHCR release checklist

This list is preparation only. Publication was not run.

- Obtain an owner-selected project license and complete third-party redistribution review.
- Resolve source and Git history privacy findings.
- Rebuild from a clean, reviewed commit and compare package manifests and candidate behavior.
- Pin or snapshot all OS package dependencies and document security update cadence.
- Re-run regression, Dagu synthetic acceptance, SBOM and vulnerability scans on the exact final image.
- Review and independently validate the proposed GitHub workflow, all action revisions and scanner provenance.
- Enable a protected release environment requiring release-manager approval.
- Restrict packages: write to the publish job only.
- Publish only an owner-approved immutable tag. Do not publish from pull requests or ordinary test runs.
- Record registry digest, source commit, SBOM, scan evidence and SHA-256 checksums.
- Verify installation from the published digest and document rollback.
- Keep OS-14 operational acceptance deferred until separately authorized.