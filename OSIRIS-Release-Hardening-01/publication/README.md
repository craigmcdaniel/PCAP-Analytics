# Publication preparation

The proposed workflow uses a manual dispatch, a publish boolean that defaults to false, tag/version consistency checks, separate qualification and publication jobs, minimal permissions and an approval environment. It transfers the exact qualified OCI archive from the read-only qualification job to the restricted publish job.

This is a draft. It has not been executed or independently validated. Review action commit pins, scanner supply chain, GitHub environment protections, artifact retention, repository access and tag protection before enabling it. GHCR publication was not performed.