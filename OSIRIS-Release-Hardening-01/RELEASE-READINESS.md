# Release readiness matrix

| Area | Status | Evidence / remaining action |
|---|---|---|
| Existing regression | PASS | 6/6 scripts, network-none candidate runtime |
| Synthetic processing | PASS | Valid, empty, malformed, repeated fixtures |
| Input/output persistence | PASS | Hash preservation, mounted output, restart recovery |
| Offline execution | PASS | Network namespace contained only loopback |
| TShark advisory | PASS | Candidate uses 4.6.11; prior image unchanged |
| SBOM | PASS | SPDX JSON and CycloneDX JSON from final candidate |
| Vulnerability scan | PASS | Trivy 0.77.0 reported no package findings |
| Privacy current tree | BLOCKED | Internal references remain; image review incomplete |
| Git history privacy | BLOCKED | Historical references found; history not rewritten |
| Licensing | BLOCKED | Owner/legal decision required |
| Dependency repeatability | PARTIAL | Base digest and TShark pinned; transitive APK versions float |
| Build reproducibility | PARTIAL | Two clean final builds and digest comparison still required |
| Runtime hardening | PASS | Non-root, no-new-privileges, cap-drop, offline tests |
| API exposure | PASS | Existing Compose host mapping is loopback-only |
| Retention/storage limits | PARTIAL | Storage guidance prepared; app-wide quotas/retention are not implemented |
| Dagu synthetic E2E | PASS | Dagu 2.28.1, 32/32 checks |
| Operational OS-14 | DEFERRED | Requires separately authorized operational capture |
| GHCR workflow | PARTIAL | Draft defaults to no publication; not executed and requires review |
| Independent review | DEFERRED | Required before any promotion |

Unexecuted or deferred checks are not represented as passing.