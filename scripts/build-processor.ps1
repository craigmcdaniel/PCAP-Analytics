$ErrorActionPreference = 'Stop'
Set-Location (Join-Path $PSScriptRoot '..')
docker build -t thoth-pcap:0.1-dev .
if ($LASTEXITCODE -ne 0) { throw 'Build failed' }
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --entrypoint tshark thoth-pcap:0.1-dev --version
if ($LASTEXITCODE -ne 0) { throw 'TShark smoke test failed' }
