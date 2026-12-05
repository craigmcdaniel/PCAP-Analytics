$ErrorActionPreference = 'Stop'
$root = 'H:\PCAP-Analytics'
$v = Get-Volume -DriveLetter H
if ($v.HealthStatus -ne 'Healthy' -or $v.SizeRemaining -lt 10GB) { throw 'Storage preflight failed' }
foreach ($dir in @('captures/incoming','captures/fixtures','output','manifests')) {
    New-Item -ItemType Directory -Path (Join-Path $root $dir) -Force | Out-Null
}
$probe = [guid]::NewGuid().ToString()
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --mount "type=bind,source=$root,target=/data" --entrypoint python3 thoth-pcap:0.1-dev -c "import os,pathlib; p=pathlib.Path('/data/output/$probe'); p.write_text('$probe'); assert p.read_text()=='$probe'; print('uid',os.getuid()); print('write/read OK')"
if ($LASTEXITCODE -ne 0) { throw 'Container mount test failed' }
$p = Join-Path $root "output/$probe"
if ((Get-Content $p -Raw) -ne $probe) { throw 'Host read mismatch' }
Remove-Item -LiteralPath $p
Get-ChildItem $root -Directory | Select-Object FullName
Write-Output 'Host/container persistence verified'
