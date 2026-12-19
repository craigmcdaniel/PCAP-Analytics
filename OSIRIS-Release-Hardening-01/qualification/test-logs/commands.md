# Qualification commands and environment

Fresh baseline invocation: scripts/test-all.ps1 using the processor and historical test images. The suite completed in 10.187 seconds with 6 passes, 0 failures and 0 skips.

Final regression invocation: scripts/test-all.ps1 -ProcessorImage osiris:qualification-rh01-final-a -HistoricalImage collector.example-pcap-history:0.1-dev -ResultsPath qualification/regression-results.json. It completed in 11.527 seconds with 6 passes, 0 failures and 0 skips.

Dagu synthetic invocation: Dagu 2.28.1 run of the supplied synthetic workflow in a disposable Dagu home, network-none worker container and assignment-created named volume. Exit status was successful, duration 13.5 seconds, 32 assertions passed.

Context exclusion acceptance: Docker Buildx local-output test copied the effective build context into a scratch image. Synthetic markers for environment files, capture files, tests, qualification output and .git were all absent, while required runtime files were present.

All timings are single-run measurements on one Windows/amd64 Docker host. They are not cross-host performance claims.