# Independent review handoff

The development checkout is on the authorized workstation in G:\Projects\OSIRIS-Release-Hardening-01. It started from 976f5e7ccff17af0f781135b3eddfd4cc210c5d5 on pcap-scaffold. No remote changes were made.

## Reproduce

From PowerShell in the development checkout:

    .\scripts\build-candidate.ps1 -Tag osiris:review
    .\scripts\test-all.ps1 -ProcessorImage osiris:review -HistoricalImage osiris-history-qualification:976f5e7 -ResultsPath .\qualification\review-results.json
    docker run --rm --network none --entrypoint tshark osiris:review --version

The synthetic Dagu workflow is qualified only with Dagu 2.28.1 and the test-only harness image. It uses a disposable named volume and network-none containers. Operational workflow use is not qualified.

## Review checklist

1. Verify the source baseline and local diff.
2. Rebuild from a clean committed tree and compare image IDs and manifests. Package snapshot and build timestamp differences are expected until controlled.
3. Inspect Dockerfile, .dockerignore, runtime identity and image labels.
4. Verify TShark, both SBOMs and a current Trivy scan.
5. Review source and history privacy findings.
6. Resolve licensing and third-party redistribution.
7. Validate the proposed GHCR workflow before enabling publication.
8. Obtain release-manager authorization for OS-14 operational capture qualification.

A prior qualification command used PowerShell's reserved HOME variable while setting Dagu's home. Dagu created its default samples under the user profile. That assignment-created directory was inspected and removed. No operational DAG definitions were modified.