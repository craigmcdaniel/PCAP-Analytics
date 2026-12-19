# OSIRIS RH02-B — Public Release Sanitization

**Disposition:** Curated review staging prepared. It is not authorized for public redistribution.
**Source:** `development/osiris-release-hardening-01` at `986c760ce1814c2cce9a3bb4aa79afa1ec5e3073`.
**Staging:** `G:\Projects\OSIRIS-Release-Staging-RH02-B`.
**History, push and publication:** untouched.

## RH01-R2 findings and scope

Reviewed `RH01-R2-REVIEW.md` before staging. Its Markdown sanitization and prior screenshot review were preserved. R2 gives both 22 files in the checkpoint narrative and 23 unique files in its final disposition. R2 reports 37 non-Markdown files requiring review but does not include their individual paths. A repeatable broader scan of tracked non-Markdown files produced 56 candidate matches. I classified all 56 rather than assuming the undocumented R2 set. The file-by-file inventory is `RH02-B-NONMARKDOWN-CLASSIFICATION.csv`.

| Classification from the broader scan | Count | Staging decision |
|---|---:|---|
| Lab-specific automation and validation scripts | 37 | Excluded. They encode environment-dependent targets and are not safe generic release examples without individual rewriting and validation. |
| Generated qualification/security evidence | 10 | Excluded. Includes SBOM, scanner and test outputs with environment/build metadata. |
| Private deployment/observability configuration | 5 | Excluded. Replaced by a synthetic Compose example. |
| Original PNGs matching the scan | 4 | Excluded. The other 14 original PNGs were excluded too, for 18 total. |

The counts classify the wider candidate set, not a claim that it exactly reproduces R2’s 37-file inventory. No sensitive matched values are reproduced in the report or classification CSV.

## Staging contents and controls

The separate staging directory contains 74 files, including 64 allowlisted tracked source/documentation files, the locked Alpine manifest and timestamp helpers, a local-only Compose example, a build guide, and a license-status notice. It contains no Git directory/history, original screenshots, generated image archives, qualification output, worker log, or worker status file.

Five Markdown files in staging had seven remaining drive-qualified path tokens. Those copies were changed to the synthetic path `C:\osiris-demo`. The original source Markdown and the earlier R2 corrections were left unchanged.

The Compose example uses a local image name and relative data directory. It publishes no host port. Lab-specific deployment scripts, Compose, Grafana/Prometheus configuration and private qualification material were excluded rather than mechanically rewritten. This avoids turning operational commands into misleading public examples.

## Verification

- Staged files: **74**
- Git directories: **0**
- PNG, archive, capture, worker-log or worker-status files: **0**
- Private hostname/path/network-pattern matches after allowing the explicit synthetic path: **0**
- Staged build helper PowerShell parse errors: **0**
- All 18 original PNG screenshots excluded
- Existing source checkout and history preserved

The release-stage build helper uses the staged manifest and does not require private Git history. It was syntax-checked, but the staging build was not run in this hygiene task.

## Release gates and limitations

- R2’s exact 37-file list could not be reconciled because the review did not enumerate it. This pass classified a broader 56-file candidate set to avoid leaving candidates unclassified.
- All original screenshots remain excluded. A future release would need new synthetic screenshots or independently sanitized replacements.
- Generated image archives remain in private Git history. The staging export contains no history or archives. No history rewrite was performed.
- No project license has been chosen. TShark/Wireshark redistribution and third-party notices remain owner/legal review gates. The staging notice states this explicitly.
- The staging export is for internal review only and is not a publication decision.

## Artifacts

- Staging manifest: `G:\Projects\OSIRIS-Release-Staging-RH02-B\RELEASE-STAGING-MANIFEST.json`
- Classification inventory: `G:\Projects\OSIRIS-Release-Hardening-01\RH02-B-NONMARKDOWN-CLASSIFICATION.csv`
- Staging build guide: `G:\Projects\OSIRIS-Release-Staging-RH02-B\BUILDING.md`
- License status: `G:\Projects\OSIRIS-Release-Staging-RH02-B\LICENSE-STATUS.md`

No commit, push, history rewrite, or publication was made.
