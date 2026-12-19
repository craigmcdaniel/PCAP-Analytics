# OSIRIS RH02-C — GHCR Workflow Corrections

**Date:** December 19, 2026
**Branch:** `development/osiris-release-hardening-01`
**Workspace:** `G:\Projects\OSIRIS-Release-Hardening-01`
**Disposition:** Corrections and local validation complete. Publication remains disabled.

## Changes

Updated the executable proposal at `.github/workflows/proposed-ghcr-release.yml` and the qualification copy at `OSIRIS-Release-Hardening-01/publication/proposed-ghcr-workflow.yaml`.

- Replaced shell interpolation of `${{ inputs.version }}` with the `RELEASE_VERSION` environment variable. Docker tag and push/build commands now consume the validated variable.
- Added `scripts/validate_release_version.py`. It accepts ASCII Docker-safe SemVer core and prerelease values, rejects malformed or injection-shaped strings, caps the tag at 128 characters and requires an exact tag/ref match in the publication verification step. SemVer build metadata is intentionally excluded because `+` is not valid in Docker tags.
- Pinned Trivy 0.77.0 to its verified OCI multi-platform index digest, `sha256:6c905f47039ccead7e05e9c452b9a880e02d5a410d7eb6b70fa71fd9f7f54a36`. The digest was checked against Docker's local image RepoDigests and `docker buildx imagetools inspect`.
- Added a hard-false condition to the publication job in both files. Even a manual dispatch with `publish=true` and a matching tag cannot run that job until an owner-approved change removes the explicit false gate.
- Kept workflow-wide and qualification permissions at `contents: read`. `packages: write` remains scoped to the disabled publication job. Removed unnecessary `id-token: write` from the qualification copy.
- Added `tests/test_ghcr_workflow_guards.py` for release-version cases, tag matching, disabled publication, digest pinning, scoped permissions and shell-interpolation regressions.

## Validation

| Check | Result |
|---|---|
| Focused Python regression tests | **5 passed**, 0 failed |
| YAML parsing of both workflow files | **Passed** with locally available `js-yaml` |
| Publication guard and permission assertions on both parsed workflows | **Passed** |
| Valid release input (`1.5.5-rc.1`) | Accepted |
| Injection-shaped release input | Rejected, exit code 2 |
| `git diff --check` | Passed, exit code 0 |
| Workflow dispatch, registry login or image upload | **Not performed** |

The first two validation attempts had command-launch issues (wrong initial working directory for unittest discovery and shell quoting/module resolution for Node). They were corrected. The final focused suite and YAML checks passed. `actionlint` is not installed in the environment, so GitHub-hosted execution semantics were not tested by actionlint or by dispatch. No publication workflow was dispatched.

## Working-tree note

The checkout already contained numerous uncommitted RH01-R2/RH02-A/RH02-B privacy and deterministic-build changes. They were preserved and not committed. RH02-C added or changed these files:

- `.github/workflows/proposed-ghcr-release.yml`
- `OSIRIS-Release-Hardening-01/publication/proposed-ghcr-workflow.yaml`
- `scripts/validate_release_version.py`
- `tests/test_ghcr_workflow_guards.py`
- `RH02-C-REPORT.md`
- `WORKER-RH02-C-EXECUTION.log`
- `WORKER-RH02-C-STATUS.json`

No push, deployment, production service change or publication occurred. The publication gate must remain in place until the owner approves a separately reviewed enabling change.
