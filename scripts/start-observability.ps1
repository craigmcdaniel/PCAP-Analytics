$ErrorActionPreference='Stop'
Set-Location G:\Projects\PCAP-Analytics
if (!(Test-Path .env)) {
  $password=[guid]::NewGuid().ToString('N')+[guid]::NewGuid().ToString('N')
  @("PCAP_DATA_ROOT=H:/PCAP-Analytics","GRAFANA_ADMIN_PASSWORD=$password") | Set-Content .env -Encoding ascii
}
docker compose up -d
if ($LASTEXITCODE -ne 0) {throw 'Compose failed'}
docker compose ps
