# Executive summary

**Recommendation: NOT READY for GHCR publication.** The hardening branch produced a local Linux/amd64 candidate with TShark 4.6.11, non-root execution, offline operation, and passing regression and synthetic Dagu checks. Publication remains blocked by unresolved source/history privacy findings, the undecided project license, and dependency/release gates.

## Verified evidence

- Starting source checkpoint: `976f5e7ccff17af0f781135b3eddfd4cc210c5d5` on `pcap-scaffold`.
- Development branch: `development/osiris-release-hardening-01`.
- Final source head is recorded in `HANDOFF.md`. Candidate application image was built from source checkpoint `f30af181ad54cd3374d0270fbf68e152832ba8a9`. The later commit contains only a test harness image-reference compatibility correction and updated qualification evidence.
- Existing regression suite: 6/6 passed, zero failures or skips. Baseline duration 10.187 seconds. Final candidate duration 11.843 seconds.
- Dagu 2.28.1 synthetic workflow: 32/32 assertions passed, zero failures or skips, runtime 13.6 seconds. Operational capture processing was not attempted.
- Trivy 0.77.0 scanned the final candidate archive with a fresh database downloaded on 2026-12-19. It reported zero package vulnerabilities. Trivy warned that its third-party SBOM may reduce detection accuracy and that its Alpine EOL list did not identify Alpine 3.25 as end-of-life.
- SPDX and CycloneDX SBOMs were regenerated from the exact candidate image.
- Two clean builds from the same committed application checkpoint produced different image digests. Package manifests matched. This demonstrates functional/package equivalence in tested behavior, not byte-identical reproducibility.
- Synthetic processing of 2, 1,000 and 10,000 packets completed. Python process RSS excludes the TShark child process.
- Read-only root filesystem smoke test passed with network disabled, all capabilities dropped, no-new-privileges, and graceful SIGTERM exit code 0.

## Release blockers

Current tracked source and available Git history contain internal hostname and workstation-path references. No confirmed credential-pattern finding was identified. Eighteen PNG artifacts could not receive reliable OCR and metadata inspection. Historical remediation is not authorized and history was not rewritten. The project license remains undecided. APK transitive dependencies resolve from a moving repository. The proposed publication workflow has not been executed and requires review.

No GHCR publication, GitHub push, production container modification, operational Dagu job modification, or production capture processing occurred.
