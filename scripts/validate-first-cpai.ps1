$ErrorActionPreference='Stop'
$root='H:\PCAP-Analytics'
$f=Get-Item "$root\captures\fixtures\cpai-5000-a16759ab-87db-4cbc-8931-8e390f0951a7.pcapng"
$hash=(Get-FileHash $f.FullName -Algorithm SHA256).Hash
if ($hash -ne '137EA560915C9593A747E791587A52E1287C795EF0E3B2CA7390092E12487FFD') {throw 'Source hash mismatch'}
$r=Invoke-RestMethod http://127.0.0.1:9190/captures -Method Post -InFile $f.FullName -ContentType application/octet-stream
$id=$r.id
for($i=0;$i -lt 150;$i++){
  $r=Invoke-RestMethod "http://127.0.0.1:9190/captures/$id"
  if($r.status -in @('complete','failed')){break}
  Start-Sleep -Seconds 1
}
$r | ConvertTo-Json -Depth 8 -Compress
if($r.status -ne 'complete' -or $r.sha256 -ne $hash -or $r.summary.packets -ne 4599){throw 'Capture validation failed'}
$rows=Get-Content "$root\output\$id.seconds.jsonl" | ForEach-Object {$_ | ConvertFrom-Json}
if(($rows | Measure-Object packets -Sum).Sum -ne 4599 -or ($rows | Measure-Object frame_bytes -Sum).Sum -ne $r.summary.frame_bytes){throw 'Bucket conservation failed'}
$http=Get-Content "$root\output\$id.http.jsonl" | ForEach-Object {$_ | ConvertFrom-Json}
$lat=@($http | Where-Object {$_.status -eq 'matched'} | ForEach-Object {[double]$_.observed_latency_seconds*1000} | Sort-Object)
[pscustomobject]@{id=$id;bucket_count=$rows.Count;peak_packets=($rows | Measure-Object packets -Maximum).Maximum;peak_bytes=($rows | Measure-Object frame_bytes -Maximum).Maximum;latency_count=$lat.Count;latency_min_ms=($lat | Measure-Object -Minimum).Minimum;latency_avg_ms=($lat | Measure-Object -Average).Average;latency_max_ms=($lat | Measure-Object -Maximum).Maximum;latency_p95_ms=if($lat.Count){$lat[[math]::Ceiling($lat.Count*.95)-1]};response_codes=@($http | Group-Object response_code | Select-Object Name,Count)} | ConvertTo-Json -Depth 5 -Compress
