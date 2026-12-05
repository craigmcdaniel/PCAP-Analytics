$ErrorActionPreference='Stop'
$root='H:\PCAP-Analytics'
$repo=Split-Path $PSScriptRoot -Parent
$tshark='C:\Program Files\Wireshark\tshark.exe'
$capinfos='C:\Program Files\Wireshark\capinfos.exe'
$results=@()
foreach($mfile in Get-ChildItem "$root\manifests\cpai-*.capture.json"){
  $m=Get-Content $mfile.FullName -Raw | ConvertFrom-Json
  $f=Get-Item $m.file
  $hash=(Get-FileHash $f.FullName).Hash
  if($hash -ne $m.sha256 -or $f.Length -ne $m.bytes){throw 'Acquisition mismatch'}
  $jobs=@(Get-ChildItem "$root\manifests\*.json" | Where-Object {$_.Name -notlike '*.capture.json'} | ForEach-Object {Get-Content $_.FullName -Raw | ConvertFrom-Json} | Where-Object {$_.sha256 -eq $hash})
  if($jobs.Count -gt 1){throw 'Duplicate jobs already exist'}
  if($jobs.Count -eq 0){$r=Invoke-RestMethod http://127.0.0.1:9190/captures -Method Post -InFile $f.FullName -ContentType application/octet-stream}
  if($jobs.Count -eq 1){$r=$jobs[0]}
  $id=$r.id
  for($i=0;$i -lt 150;$i++){
    $r=Invoke-RestMethod "http://127.0.0.1:9190/captures/$id"
    if($r.status -in @('complete','failed')){break}
    Start-Sleep -Seconds 1
  }
  if($r.status -ne 'complete' -or $r.sha256 -ne $hash){throw 'Ingestion failed'}
  if((Get-FileHash "$root\captures\incoming\$id.pcap").Hash -ne $hash){throw 'Stored hash mismatch'}
  $native=@(& $tshark -n -2 -r $f.FullName -d 'tcp.port==32168,http' -T fields -E occurrence=f -e frame.time_epoch -e frame.len -e http.request.method -e http.response.code -e http.request_in -e frame.number -e tcp.stream)
  if($LASTEXITCODE -ne 0){throw 'Native tshark failed'}
  $bytes=0L; $first=[decimal]::MaxValue; $last=[decimal]::MinValue; $req=@{}; $res=@()
  foreach($line in $native){
    $v=$line.Split([char]9); $t=[decimal]$v[0]; $bytes += [long]$v[1]
    if($t -lt $first){$first=$t}; if($t -gt $last){$last=$t}
    if($v[2]){$req["$($v[6]):$($v[5])"]=$t}
    if($v[3]){$res+=,@($v[6],$v[4],$t)}
  }
  $matched=0; $seen=@{}; $lat=@()
  foreach($v in $res){$key="$($v[0]):$($v[1])"; if($req.ContainsKey($key)){$matched++;$seen[$key]=1;$lat+=1000*($v[2]-$req[$key])}}
  $s=$r.summary
  if($native.Count -ne $s.packets -or $bytes -ne $s.frame_bytes -or $first -ne [decimal]$s.first_epoch -or $last -ne [decimal]$s.last_epoch -or $matched -ne $s.http_transactions.matched -or ($res.Count-$matched) -ne $s.http_transactions.unmatched_response -or ($req.Count-$seen.Count) -ne $s.http_transactions.unmatched_request){Write-Output ([pscustomobject]@{native_packets=$native.Count;native_bytes=$bytes;native_first=$first;native_last=$last;native_matched=$matched;native_unmatched_response=($res.Count-$matched);native_unmatched_request=($req.Count-$seen.Count);processor=$s}|ConvertTo-Json -Depth 5 -Compress); throw 'Native comparison failed'}
  $rows=@(Get-Content "$root\output\$id.seconds.jsonl" | ForEach-Object {$_ | ConvertFrom-Json})
  if(($rows|Measure-Object packets -Sum).Sum -ne $s.packets -or ($rows|Measure-Object frame_bytes -Sum).Sum -ne $bytes){throw 'Bucket conservation failed'}
  $history=@(docker exec thoth-pcap-historical-1 python -c "import urllib.request; print(urllib.request.urlopen('http://127.0.0.1:9191/seconds?capture_id=$id').read().decode())" | ConvertFrom-Json | ForEach-Object { $_ })
  if($LASTEXITCODE -ne 0 -or ($history|Measure-Object packets -Sum).Sum -ne $s.packets -or ($history|Measure-Object frame_bytes -Sum).Sum -ne $bytes){throw 'Historical comparison failed'}
  $lat=@($lat|Sort-Object)
  $result=[pscustomobject]@{fixture=$m.id;id=$id;sha256=$hash;bytes=$f.Length;packets=$s.packets;frame_bytes=$bytes;first_epoch=$s.first_epoch;last_epoch=$s.last_epoch;matched=$matched;unmatched_response=$s.http_transactions.unmatched_response;unmatched_request=$s.http_transactions.unmatched_request;buckets=$rows.Count;historical_buckets=$history.Count;processing_seconds=$r.processing_seconds;mean_ms=($lat|Measure-Object -Average).Average;p95_ms=if($lat.Count){$lat[[math]::Ceiling($lat.Count*.95)-1]}}
  $results+= $result
  $result|ConvertTo-Json -Compress
}
$results|ConvertTo-Json -Depth 5 | Set-Content "$root\phase2-validation.json" -Encoding UTF8
