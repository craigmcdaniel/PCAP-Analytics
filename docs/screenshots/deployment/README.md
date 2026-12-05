# Deployment screenshots

Reference deployment on INFINITY, December 5, 2026. These are observations of the working development environment, not minimum hardware requirements or a fresh-install acceptance test.

| Screenshot | Evidence |
| --- | --- |
| [Docker Desktop lifecycle](01-docker-desktop-lifecycle.png) | Four running Compose services and successful Prometheus metrics requests. |
| [WSL idle resources](02-wsl-idle-resources.png) | Shared WSL memory and CPU snapshot; not THOTH-exclusive usage. |
| [WSL process details](03-wsl-process-details.png) | Process memory and commit size; account identifier redacted. |
| [Historical image layers](04-historical-image-layers.png) | Python base and pinned DuckDB dependency. |
| [Historical runtime](05-historical-image-runtime.png) | Application files, non-root user and startup command. |
| [Historical image scan](06-historical-image-scout.png) | Docker Scout snapshot reporting 52 findings in the historical image. Review and remediation remain open; this is not a security certification. |

Container lifecycle controls are available through Docker Desktop. Portable installation and teardown/recovery validation remain separate development objectives.
