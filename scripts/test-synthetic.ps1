$ErrorActionPreference = 'Stop'
Set-Location (Split-Path $PSScriptRoot -Parent)
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --mount "type=bind,source=$((Get-Location).Path)\tests,target=/tests,readonly" -e PYTHONPATH=/app --entrypoint python3 thoth-pcap:0.1-dev /tests/test_synthetic.py
if ($LASTEXITCODE -ne 0) { throw 'Synthetic test failed' }
