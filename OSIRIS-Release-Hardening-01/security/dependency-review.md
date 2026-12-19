# Dependency review

The candidate uses Python 3.13.18 from an immutable Python 3.13 Alpine base digest and installs TShark 4.6.11-r0. The project installs no Python packages at runtime. Unused pip, pip metadata and bundled ensurepip wheels were removed from the final runtime layer.

The December 16, 2026 Wireshark advisories identify 4.6.0 through 4.6.10 as affected and 4.6.11 as fixed. The candidate's installed version is 4.6.11. See official advisories such as https://www.wireshark.org/security/wnpa-sec-2026-158.html and the 4.6.11 release notice at https://www.wireshark.org/news/20261216.html.

Alpine packages are upgraded from the configured repository at build time. TShark's package version is constrained, but transitive APK package versions and repository metadata are not snapshot-pinned. This improves patch pickup but prevents fully repeatable dependency resolution. A future release pipeline should record and verify the exact APK package manifest or use a dated, verified repository snapshot plus an explicit update policy.

The historical image was not modified. Only the candidate was changed. Image-derived SBOMs are supplied. TShark/Wireshark redistribution obligations require owner/legal review.