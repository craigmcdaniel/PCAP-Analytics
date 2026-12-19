# OSIRIS RH02-E — Script Consolidation

**Disposition:** Implemented and locally verified. No push, publication or production changes.

## Inventory and decisions

`qualification/RH02-E-script-inventory.json` inventories 45 files under `scripts/`, with purpose, dependency indicators and static filename callers. Dynamic or external callers may be missing. Review callers before retiring any script.

| Area | Decision |
|---|---|
| Candidate and paired builds | Extracted shared context staging, timestamp normalization and Docker arguments into `scripts/OsirisBuild.psm1`. Existing PowerShell entry points retain their parameters. |
| Regression | Retained `test-all.ps1` as the isolated Docker runner. Individual test scripts overlap with it; some target historical environment paths, so they remain for review and are not invoked by the CLI. |
| Lock and image helpers | Retained build-time APK installation, timestamp normalization and lock verification helpers. The Dockerfile depends on their filenames. |
| Observability, exports and integration | Retained environment-bound scripts and historical migration utilities. They have external or uncertain callers and can change services or data. The CLI does not invoke them. |
| Dagu | Existing YAML uses the Docker action and synthetic fixture directly. No workflow or production job was changed. |

## Primary entry point

Use `python scripts/osiris.py --help` and the `build`, `test`, `validate`, `audit`, `package` subcommands. Examples and exit codes are in `scripts/README.md`.

The shared Python module handles flushed JSONL execution journals, source/lock checks, staging exclusions and deterministic ZIP creation. Packaging requires a curated staging marker, rejects common sensitive/generated file types, refuses overwrite and verifies the ZIP. It does not establish privacy or redistribution approval. Logs are local and may contain child output.

Exit codes are 0 success, 1 execution failure, 2 CLI usage and 3 validation failure. Paired builds require a new results path. Existing historical evidence was preserved.

## Verification

- PowerShell parser: shared module and both build wrappers, 0 errors.
- New tooling tests: 4 passed, 0 failed. Existing GHCR guard tests: 5 passed.
- CLI source validation: 65 APK records; staging exclusion check: 74 files.
- Single candidate build and two independent paired builds completed. Pair image ID `sha256:80499f7e950e2472e694289f6fe5432ba5be55946443f9279584c8032419e1df`, matching layers and context hashes. Context and layer digests also matched the RH02-A candidate. The image ID differs from RH02-A because the version label differs.
- Existing synthetic regression via CLI on the new paired image: **6 passed, 0 failed, 0 skipped**, 12.639 seconds. Results: `qualification/RH02-E-final-regression.json`.
- Synthetic package CLI succeeded. A repeated output path was rejected with exit 3.
- `git diff --check` passed. Git reported Windows line-ending warnings.

## Limits and preservation

Dagu itself was not rerun because its existing container action and workflow files were unchanged. The original individual scripts remain. Two build wrappers were refactored and exercised with real local builds. No operational scripts were run. The existing working tree contains prior uncommitted RH01/RH02 changes; these were preserved. No commit was made.
