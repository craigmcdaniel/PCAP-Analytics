$ErrorActionPreference = 'Stop'
Set-Location (Join-Path $PSScriptRoot '..')
$oldRoot = $env:PCAP_DATA_ROOT
$oldPassword = $env:GRAFANA_ADMIN_PASSWORD
try {
    $env:PCAP_DATA_ROOT = 'H:/PCAP-Analytics'
    $env:GRAFANA_ADMIN_PASSWORD = 'validation-only-not-for-deployment'
    docker compose config --quiet
    if ($LASTEXITCODE -ne 0) { throw 'Compose validation failed' }
    docker compose config --services
    if ($LASTEXITCODE -ne 0) { throw 'Service listing failed' }
} finally {
    $env:PCAP_DATA_ROOT = $oldRoot
    $env:GRAFANA_ADMIN_PASSWORD = $oldPassword
}
