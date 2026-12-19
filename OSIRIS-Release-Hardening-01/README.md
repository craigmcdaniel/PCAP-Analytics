# OSIRIS Release Hardening 01

This package records local, isolated pre-release qualification for the packet processor. No publication authority was granted. No image or commit was pushed or published.

## Decision

**NOT READY for GHCR publication.** The candidate passed all six existing regression scripts and a synthetic Dagu 2.28.1 workflow with 32/32 assertions. It includes patched TShark 4.6.11 and runs unprivileged. Release blockers remain for current-source and history privacy disposition, project licensing, moving transitive package versions, and independent review.

## Contents

The `qualification`, `security`, `build`, `orchestration`, `publication`, `licensing`, and `documentation` folders contain machine-readable evidence, reports, proposed workflows, and remaining gates. Synthetic captures only. No operational packet capture or production configuration is included.

The optional `build/candidate-image.tar` is a locally built Docker image archive for `osiris:rh01-repro-b`. Verify it with the adjacent package checksum manifest before loading.

See `HANDOFF.md` for exact source checkpoints, reproducible commands, known deviations, and reviewer steps.
