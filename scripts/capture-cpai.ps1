$ErrorActionPreference = 'Stop'
$root = 'H:\PCAP-Analytics'
$iface = '\Device\NPF_{A136EA71-27BF-4CFB-8BC1-37330707D5A9}'
$dumpcap = 'C:\Program Files\Wireshark\dumpcap.exe'
foreach ($kb in @(5000,25000,49000)) {
    $id = 'cpai-' + $kb + '-' + [guid]::NewGuid().ToString()
    $file = Join-Path $root "captures\fixtures\$id.pcapng"
    $start = [DateTime]::UtcNow.ToString('o')
    & $dumpcap -q -i $iface -f 'tcp port 32168' -a "filesize:$kb" -a duration:120 -w $file
    if ($LASTEXITCODE -ne 0) { throw 'Capture failed' }
    $m = [ordered]@{id=$id; interface=$iface; filter='tcp port 32168'; start_utc=$start; end_utc=[DateTime]::UtcNow.ToString('o'); target_kb=$kb; bytes=(Get-Item $file).Length; sha256=(Get-FileHash $file -Algorithm SHA256).Hash; file=$file}
    $m | ConvertTo-Json | Set-Content (Join-Path $root "manifests\$id.capture.json") -Encoding ascii
    $m | ConvertTo-Json -Compress
}
