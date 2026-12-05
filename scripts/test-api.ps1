$ErrorActionPreference = 'Stop'
Set-Location (Split-Path $PSScriptRoot -Parent)
$root = Join-Path 'H:\PCAP-Analytics' ('integration-' + [guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $root | Out-Null
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --memory 2g --cpus 2 --mount "type=bind,source=$root,target=/data" --mount "type=bind,source=$((Get-Location).Path)\tests,target=/tests,readonly" --entrypoint sh thoth-pcap:0.1-dev -c 'python3 /app/pcap-processor.py & python3 /tests/test_api.py'
if ($LASTEXITCODE -ne 0) { throw "Integration failed; evidence retained at $root" }
Get-ChildItem "$root\manifests" | ForEach-Object { Get-Content $_.FullName }
Get-ChildItem "$root\output" | Select Name,Length
Write-Output "Evidence retained at $root"
