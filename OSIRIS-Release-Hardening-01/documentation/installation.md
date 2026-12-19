# Local installation

Build from a reviewed source checkout using scripts/build-candidate.ps1 -Tag osiris:local. Do not pull from GHCR until the release manager publishes an approved version.

Run offline against a single capture by mounting the capture input directory read-only and a separate derived-output directory at the application's configured data path. The processor API is unauthenticated. Do not publish a host port unless required. For local access only, bind the host side to 127.0.0.1. No host network, privileged mode or packet-capture capabilities are required for file processing.