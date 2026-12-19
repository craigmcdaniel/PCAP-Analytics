# Build reproducibility report

Two clean no-cache builds were completed on the same Linux/amd64 Docker Engine from the committed application checkpoint `f30af181ad54cd3374d0270fbf68e152832ba8a9`, with the pinned Python base digest and TShark 4.6.11-r0 constraint.

| Build | Tag | Image ID / digest | Inspect size |
|---|---|---|---:|
| A | `osiris:rh01-repro-a` | `sha256:b264312dafd888c0c49c64e0769e25dc6ae9f1bb750c10baa5cd429f1ed3c96a` | 57,782,911 bytes |
| B | `osiris:rh01-repro-b` | `sha256:1c6ba7d5e580693c645568ca788996c42b30f1e3c125a4352bf180a282a6c838` | 57,782,886 bytes |

The final candidate tag points to build B. Its OCI revision label is the application build checkpoint above. The later handoff commit contains qualification/test tooling and evidence only. No processor source changed after the candidate build checkpoint.

The image digests differ. The installed package manifests compared equal, and both builds passed the same six-script regression suite and isolated synthetic workflow. This supports functional/package equivalence for tested cases. It does **not** establish byte-identical reproducibility. The 25-byte inspect-size difference and digest change remain unexplained at the layer/config metadata level. APK dependency resolution uses a moving Alpine repository, so repeat builds are not fully dependency-reproducible.

A separate image-store size discrepancy also remains. For build B, `docker image ls` displayed 257 MB, `docker image inspect` reported 57,782,886 bytes, and `docker save` produced a 57,801,728-byte archive. The archive is checksum-verified. Reviewer should assess Docker Desktop/containerd size reporting before release.

Build commands and metadata are in `build-evidence.json` and `image-metadata.json`. Do not describe the build as reproducible until dependency snapshots and image metadata differences have been resolved and independently verified.
