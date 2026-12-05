$ErrorActionPreference = 'Stop'
Set-Location (Join-Path $PSScriptRoot '..')
git status --short
git remote -v
Get-Command docker,wsl,tshark,zeek -ErrorAction SilentlyContinue | Select-Object Name,Source
Get-PSDrive G,H | Select-Object Name,Free
Test-Path H:\PCAP-Analytics
docker version --format '{{.Server.Version}}'
wsl --list --quiet
git grep -n -i weather -- Dockerfile compose.yaml install.sh run-pcap.sh reset-pcap.sh unmount-pcap.sh grafana/provisioning
