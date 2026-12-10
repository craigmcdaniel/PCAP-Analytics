param([ValidateSet('Ready','Stop')][string]$Action)
$ErrorActionPreference = 'Stop'
Set-Location 'G:\Projects\PCAP-Analytics'
if ($Action -eq 'Stop') {
    docker compose -p thoth-pcap stop
    if ($LASTEXITCODE -ne 0) { exit 1 }
    $running = @(docker compose -p thoth-pcap ps --status running -q)
    if ($LASTEXITCODE -ne 0 -or $running.Count -gt 0) { throw 'Shutdown verification failed' }
    Write-Output 'PCAP stack stopped; volumes retained'
    exit 0
}
foreach ($url in @('http://127.0.0.1:3001/api/health','http://127.0.0.1:9091/-/ready','http://127.0.0.1:9190/metrics')) {
    $ready = $false
    for ($i=0; $i -lt 30; $i++) {
        try {
            $r = Invoke-WebRequest -UseBasicParsing -Uri $url -TimeoutSec 3
            if ($r.StatusCode -eq 200) { $ready = $true; break }
        } catch {}
        Start-Sleep -Seconds 2
    }
    if (-not $ready) { throw "Not ready: $url" }
    Write-Output "Ready: $url"
}
