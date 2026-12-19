# OS-14 operational acceptance procedure

Status is DEFERRED. Do not use operational captures until the release manager explicitly authorizes the target and capture handling.

For a separately approved test, select one non-sensitive capture from an owner-approved read-only input location. Record a digest and access authorization before processing. Run the exact reviewed candidate image through Dagu with explicit parameters, no host networking, no privileged mode and bounded CPU, memory and time. Write output to a new isolated destination. Verify the processor exit code, manifest status, output schema, capture hash preservation and Dagu receipt. Compare expected results without exposing payload data. Preserve the source capture and unrelated records. Remove only test-created resources after evidence capture.

Operational capture processing remains unverified and is not a release pass.