# Independent engineering review handoff

## Checkpoints and scope

- Repository origin: `https://github.com/craigmcdaniel/PCAP-Analytics.git`
- Starting checkpoint: `976f5e7ccff17af0f781135b3eddfd4cc210c5d5`, branch `pcap-scaffold`
- Development branch: `development/osiris-release-hardening-01`
- Candidate application build checkpoint: `f30af181ad54cd3374d0270fbf68e152832ba8a9`
- Final local handoff checkpoint: recorded in root manifest after commit.
- Candidate: `osiris:rh01-repro-b`, Linux/amd64. Image and SBOM evidence are under `build/` and `security/`.

Candidate application content is from f30af18. The later handoff commit contains only qualification/test harness changes and evidence updates. No application processor source changed after the candidate build checkpoint.

## Reproduce

From PowerShell in the development checkout:

    git status --short --branch
    git show --stat --oneline HEAD
    .\scripts\build-candidate.ps1 -Tag osiris:review -Version 0.1.0-dev-review
    .\scripts\test-all.ps1 -ProcessorImage osiris:review -HistoricalImage collector.example-pcap-history:0.1-dev -ResultsPath .\qualification\review-results.json
    docker run --rm --network none --entrypoint tshark osiris:review --version

The tested Docker Desktop installation can expose a Buildx provenance-index tag that is runnable while `docker image inspect <tag>` fails. The updated scripts resolve the local tag to its immutable image ID before inspection. Review that behavior in the scripts. This was a harness compatibility issue, not a processor test failure.

The synthetic Dagu workflow is qualified only with Dagu 2.28.1 and the test-only harness image. It uses a disposable named volume and network-none containers. Operational workflow use remains unqualified.

## Review checklist

1. Verify the source checkpoint, final local commit, branch diff, and clean tree.
2. Verify package checksums and candidate archive digest.
3. Rebuild the candidate and compare image ID, package manifest, and behavior.
4. Inspect Dockerfile, both Docker ignore files, runtime identity, and OCI labels.
5. Verify installed TShark, both SBOMs, and current Trivy results.
6. Review source and history privacy findings. No history rewrite was performed.
7. Resolve project licensing and third-party redistribution obligations.
8. Review the proposed GHCR workflow before enabling any publication.
9. Separately authorize operational OS-14 acceptance if desired.

## Deviations and local-history note

A prior qualification command used PowerShell's reserved `HOME` variable while setting Dagu's home. Dagu created its default sample DAGs under the user profile. The assignment-created directory was inspected and removed. No operational DAG definition was modified.

Two generated candidate image archives were accidentally included in an early local development commit, then removed from the branch tip by a follow-up commit. Their blobs remain reachable in this unpushed local branch history. Do not publish this branch history until the release manager reviews that fact and chooses the appropriate repository cleanup process. No history rewriting was performed, consistent with the assignment restriction.

A Docker image inspection by mutable tag initially failed in this environment despite successful `docker run`. The regression/build scripts were corrected to inspect the immutable local image ID. The final full regression run passed after this correction.
