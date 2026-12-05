$ErrorActionPreference='Stop'
Set-Location (Split-Path $PSScriptRoot -Parent)
docker build -f Dockerfile.historical -t thoth-pcap-history:0.1-dev .
if ($LASTEXITCODE -ne 0) {throw 'build failed'}
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --mount "type=bind,source=$((Get-Location).Path)\tests,target=/tests,readonly" -e PYTHONPATH=/app --entrypoint python thoth-pcap-history:0.1-dev /tests/test_historical.py
if ($LASTEXITCODE -ne 0) {throw 'test failed'}
