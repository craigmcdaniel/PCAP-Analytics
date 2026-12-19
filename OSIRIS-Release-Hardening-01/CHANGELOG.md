# Change log

## Release Hardening 01

- Pinned the Python base image by digest and constrained TShark to 4.6.11-r0.
- Hardened runtime identity and writable paths, removed runtime pip tooling, and established an allowlist Docker build context.
- Added unified regression runner and local candidate build helper.
- Added isolated Dagu synthetic qualification and performance harness.
- Added source/history privacy, dependency, licensing, storage, publication and reviewer documentation.
- Corrected Docker Desktop Buildx provenance-tag handling in the regression and build helper by resolving immutable local image IDs before inspect.
- Built and qualified local candidate `osiris:rh01-repro-b`. No publication performed.
