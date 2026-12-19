# Runtime hardening

Candidate behavior verified:

- Runs as pcap UID 101/GID 103 rather than root.
- Does not declare host ports or host networking.
- Supports SIGTERM and has a health check against the local health endpoint.
- Test containers used network none, dropped all Linux capabilities, no-new-privileges, 1 GiB memory and 1 CPU.
- Regression data was mounted on a bounded temporary filesystem owned by the container user.
- API bind inside container is 0.0.0.0. Existing Compose host publication is loopback-only. Do not publish this unauthenticated API to a LAN or Internet address.

Read-only root operation was not fully qualified for all processing paths. Runtime writes are expected under the configured data directory and temporary path. Disk quotas and maximum storage retention are not enforced by the application. Do not add packet-capture capabilities or privileged mode.