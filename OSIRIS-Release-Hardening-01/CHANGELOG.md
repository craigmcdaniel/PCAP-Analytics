# Change log

## Release Hardening 01

- Updated container build to use immutable Python base digest and TShark 4.6.11.
- Upgraded Alpine packages at image build and removed unused pip tooling from runtime.
- Added a non-root runtime user, health check, SIGTERM stop signal and data-directory ownership.
- Added a Docker build-context allowlist.
- Added a six-script regression runner with isolation and machine-readable results.
- Added a candidate build helper, synthetic Dagu workflow, performance harness and qualification evidence.
- No processor feature or API behavior was intentionally redesigned.