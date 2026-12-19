# OSIRIS RH02-A — Deterministic Builds

**Outcome:** PASS for the requested two-build reproducibility check and regression rerun.
**Source branch/checkpoint:** `development/osiris-release-hardening-01` at `986c760ce1814c2cce9a3bb4aa79afa1ec5e3073`.
**Candidate version label:** `0.1.0-dev-rh02-a`
**Build host:** Windows / Docker Engine 28.1.1, Buildx v0.23.0-desktop.1, linux/amd64.
**No commit, push, publication, deployment, or production-service change was made.**

## Baseline and preservation

Read `RH01-R3-REVIEW.md` before changing source. Its layer investigation attributed the former digest variance to APK’s timestamped `/var/log/apk.log` and filesystem metadata. The report also warned that `apk upgrade` follows a moving repository.

The pre-existing privacy corrections remain in the working tree. The existing image `osiris:rh01-repro-b` was not retagged or removed. Its image ID remains `sha256:1c6ba7d5e580693c645568ca788996c42b30f1e3c125a4352bf180a282a6c838`.

## Changes made

- Replaced `apk upgrade` plus a single TShark pin with an exact version install from `apk-packages.lock.json`.
- Locked all 65 installed Alpine database records, including the base virtual package. The 64 installable records include package name, version, architecture and APK checksum identity.
- The install helper checks configured repositories against the manifest, installs sorted exact package constraints, and fails if the resulting full APK inventory differs from the lock.
- Removed `/var/log/apk.log` and APK cache before the image layer is committed.
- Added a final filesystem normalizer that sets image inode timestamps to the source commit’s `SOURCE_DATE_EPOCH`, while excluding Docker-injected read-only host files and kernel-managed pseudo-filesystems.
- Staged application files under one normalized `app/` directory to prevent COPY-created parent-directory timestamps from varying between builds.
- Kept the processor build context default-deny. The staged build contains only the Dockerfile, lock, timestamp/install helpers and processor files.
- Updated the single-candidate build script to use the same isolated staging pattern.

The lock manifest SHA-256 is `96D07286C44D6AAF4279839BF4A2D6114AF7B42E5BF9D75037465890FD14F30A`. The base remains pinned to `python:3.13-alpine@sha256:2dafa4c95926379dcc636436837cce19e084c7c42cf65f141e011529febca06e`. TShark remains pinned at `4.6.11-r0`.

## Build comparison

Two clean builds ran in separate temporary contexts with `--pull --no-cache`, provenance and SBOM generation disabled for local image loading, the same pinned base, same locked package inputs, version, revision label and source-date epoch.

| Measure | Build 1 | Build 2 | Result |
|---|---|---|---|
| Tag | `osiris:rh02-a-1` | `osiris:rh02-a-2` | Separate tags |
| Docker image ID | `sha256:0c9f8d5ca3ef9805f14a2def333447f94d2247537da0b9be415ccaa98c3588e2` | Same | Identical |
| Docker-reported image size | 69,927,185 bytes | Same | Identical |
| Platform | linux/amd64 | Same | Identical |
| Canonical staged-file SHA-256 | `7cc1a609b26e803da88af05a8ef24ecb18773a1560e78738fdaaaf8498e657b9` | Same | Identical |
| RootFS layer digests | 8 | Same 8 digests | Identical |

This demonstrates byte-identical local image IDs and layer digests across these two builds on the same Docker/BuildKit host. It does not establish cross-platform or cross-builder reproducibility, nor a registry manifest digest.

During correction, an intermediate pair differed only in directory mtimes created by package/user setup and separate COPY steps. Tar-level comparison identified the affected entries. Moving normalization after setup and staging the app tree as one directory resolved the differences. An early build attempt also tried to touch read-only BuildKit bind mounts and Docker-injected `/etc/hosts`; those are now excluded from timestamp normalization.

## Verification

- Existing regression runner: `scripts/test-all.ps1`.
- Processor image: `osiris:rh02-a-1`.
- Historical test image: `thoth-pcap-history:0.1-dev`, ID `sha256:b73afc6ca82d634e309e3ba13f09b1b60ecbeda45a5472afdd8c597ece853f15`.
- Result: **6 passed, 0 failed, 0 skipped**, 12.436 seconds.
- TShark in candidate: **4.6.11**.
- Runtime-only verification: full 65-record APK lock matched; APK log absent; temporary install helper absent; read-only container check passed.
- PowerShell parser checks passed for both candidate-build scripts. `git diff --check` exited 0.

Machine-readable results are in `qualification/RH02-A-build-results.json` and `qualification/RH02-A-regression-results.json`.

The existing single-image entry point was also smoke-tested with a temporary tag. It produced the same image ID as the paired builds, then only the temporary tag was removed. The two RH02 candidate tags remain.

## Remaining differences and limitations

- No differences remained in image IDs, layer digests, staged input-file hashes or image size across the successful pair.
- Package versions and APK database checksum identities are locked, and the pinned base is immutable. Alpine repository endpoints remain the configured live v3.25 main/community repositories rather than a locally archived snapshot. A future rebuild therefore depends on the exact signed package artifacts still being available there. If long-term rebuildability is required, mirror/vendor the locked APK archives and repository index. No archive mirror was added in this task.
- Both builds were performed on one host and one architecture. The result is evidence for this controlled pair only.
- The working tree is intentionally not clean because the R2 privacy corrections were explicitly preserved, along with RH02-A changes and execution evidence. No cleanup or commit was requested.

## Reproduction

From the repository in PowerShell:

```powershell
.\scripts\build-deterministic-candidates.ps1
.\scripts\test-all.ps1 -ProcessorImage osiris:rh02-a-1 -HistoricalImage thoth-pcap-history:0.1-dev -ResultsPath .\qualification\RH02-A-regression-results.json
```

The build script creates two separate temporary build contexts and fails if the image IDs differ. It removes only those temporary contexts afterward.

## Changed and added files

RH02-A changes:
- `Dockerfile`, `.dockerignore`
- `apk-packages.lock.json`
- `scripts/build-candidate.ps1`
- `scripts/build-deterministic-candidates.ps1`
- `scripts/install-locked-apks.py`
- `scripts/normalize-image-timestamps.py`
- `scripts/compare-image-layers.py`
- `scripts/verify-package-lock.py`
- `qualification/RH02-A-build-results.json`
- `qualification/RH02-A-regression-results.json`
- `RH02-A-REPORT.md`
- `WORKER-RH02-A-EXECUTION.log`
- `WORKER-RH02-A-STATUS.json`

No R2 privacy correction was reverted or overwritten.
