# OSIRIS RH02-F — Consolidation Acceptance

**Disposition:** Local consolidation accepted for engineering use. Publication remains unauthorized.

## Independent verification

- Reviewed RH02-E report, CLI, shared build module, inventory and recorded build/regression evidence.
- CLI source validation passed for 65 APK records. Tooling tests 4/4 and GHCR guard tests 5/5 passed.
- Synthetic CLI audit and package succeeded. An existing output was rejected with exit 3. Journal recorded start, outcome and end events.
- Re-ran the six isolated synthetic regression scripts through the CLI: 6 passed, 0 failed, 0 skipped, 12.868 seconds. See `qualification/RH02-F-regression-results.json`.
- Docker's image listing and inspection by immutable ID confirmed both RH02-E tags resolve to `sha256:80499f7e950e2472e694289f6fe5432ba5be55946443f9279584c8032419e1df`. Live layers and context label matched the recorded pair. Direct multi-tag inspection initially failed, so inspection by ID was used.
- The lock SHA-256 was `96d07286c44d6aaf4279839bf4a2d6114af7b42e5bf9d75037465890fd14f30a`. An isolated read-only container check matched all 65 installed APK records, with no APK log or install helper present. TShark reported 4.6.11.

## Retirement review

The static inventory is useful for identifying candidates, but cannot establish absence of external callers.

| Script | Disposition |
|---|---|
| `test-synthetic.ps1` | Candidate after confirming external callers use the same fixture and image. The unified test covers the synthetic test. |
| `build-processor.ps1` | Candidate after checking legacy image-tag consumers. The unified build replaces candidate builds. |
| `test-historical.ps1` | Retain for now. It builds the historical image; the unified test expects an existing image. |
| `test-api.ps1`, `test-observability.ps1` | Retain pending owner review. They reference environment-bound resources and are not equivalent to the isolated runner. |
| Integration, export and rebranding utilities | Retain as historical tools until external callers and data effects are reviewed. |

No legacy scripts or evidence were deleted. Dagu YAML remains unchanged and continues to use its existing Docker action. No operational Dagu job was run.

## Checkpoint scope

Reviewed the accumulated RH01/RH02 tracked changes and the named RH02 evidence and tooling files. Worker logs and status JSON are local-only and excluded by Git ignore rules. The checkpoint is for local engineering review. It is not a sanitized public export or a release authorization.

The first revision of this branch was `986c760ce1814c2cce9a3bb4aa79afa1ec5e3073`. See the worker status for the resulting local checkpoint.

## Remaining publication gate

The primary hard-disabled publish job calls the version validator without checking out source. Add a pinned checkout and independently review the publication path before any future enabling change. No workflow was dispatched. No release approval is implied.
