# Release readiness

**Decision: NOT READY for publication.** This is a local engineering candidate and evidence package for independent review.

| Gate | Status | Evidence and remaining action |
|---|---|---|
| Existing regression suite | PASS | 6/6 scripts, 0 failures, 0 skips, network-none candidate execution |
| Synthetic processing and input preservation | PASS | Valid, empty, malformed, repeat-processing and schema checks; input hash preserved |
| Output persistence and offline behavior | PASS | Mounted output survives container removal/restart; no network access |
| Graceful shutdown | PASS | Read-only-root smoke test stopped cleanly with exit 0 |
| TShark advisory remediation | PASS | Candidate has TShark 4.6.11-r0; installed version verified in image |
| SBOM | PASS | SPDX and CycloneDX generated from candidate image |
| Candidate image vulnerability scan | PASS with limitations | Trivy 0.77.0, fresh database, zero findings; tool emitted third-party SBOM accuracy warning |
| Current source privacy | BLOCKED | Internal hostname/path references and 18 unreviewed PNGs remain; sanitize or explicitly disposition before public release |
| Git-history privacy | BLOCKED | Historical internal hostname/path references found; owner must decide history remediation |
| Project licensing | BLOCKED | No project license selected; owner/legal review needed for redistribution |
| Dependency integrity | PARTIAL | Python base digest and TShark version pinned; transitive Alpine package versions still float |
| Build reproducibility | PARTIAL | Two clean builds have different image digests despite matching package manifests and passing behavior |
| Runtime hardening | PASS | Non-root, no-new-privileges, dropped capabilities, offline test |
| API exposure | PASS with deployment condition | Image publishes no host ports. Compose example binds host access to loopback. API inside container is unauthenticated and must not be exposed to LAN/Internet |
| Storage/retention | PARTIAL | Storage contract documented; quotas and product retention enforcement are not implemented |
| Dagu synthetic end-to-end | PASS | Dagu 2.28.1 synthetic workflow, 32/32 assertions |
| Operational OS-14 | DEFERRED | Requires separate authorization and authorized operational capture |
| Proposed GHCR workflow | PARTIAL | Publication disabled by default; not executed, actions and publication protections need review |
| Performance | PARTIAL | Synthetic throughput and Python RSS recorded; child-process peak memory, CPU, temp peak and production capacity not measured |
| Independent review | DEFERRED | No release promotion until reviewer approval |

Deferred or incomplete checks are not counted as passes. The candidate is suitable for independent engineering review only.
