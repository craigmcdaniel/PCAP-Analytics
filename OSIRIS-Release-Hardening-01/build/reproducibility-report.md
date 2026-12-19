# Build reproducibility report

The Dockerfile pins the Python base image by immutable digest and constrains TShark to 4.6.11-r0. Alpine package upgrades are resolved at build time from a moving repository. OCI creation metadata includes the build time. These factors can produce different image IDs across clean builds.

A historical qualification produced different image digests across two clean builds. Two independent clean builds from the final committed source still need to be run and compared before this report can claim final candidate reproducibility. Do not claim byte-identical reproducibility. Compare package manifests and functional regression outputs separately.