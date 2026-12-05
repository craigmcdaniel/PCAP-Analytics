$ErrorActionPreference='Stop'
$root='H:\PCAP-Analytics'
$repo=Split-Path $PSScriptRoot -Parent
$cfg=docker inspect thoth-pcap-grafana-1 | ConvertFrom-Json
$pw=($cfg.Config.Env | Where-Object {$_ -like 'GF_SECURITY_ADMIN_PASSWORD=*'}) -replace '^GF_SECURITY_ADMIN_PASSWORD=',''
if(-not $pw){throw 'Grafana credential unavailable'}
$auth=[Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("admin:$pw"))
$headers=@{Authorization="Basic $auth"}
$dashboard=Get-Content "$repo\grafana\dashboards\thoth-network.json" -Raw|ConvertFrom-Json
foreach($mfile in Get-ChildItem "$root\manifests\cpai-*.capture.json"){
 $m=Get-Content $mfile.FullName -Raw|ConvertFrom-Json
 $jobs=@(Get-ChildItem "$root\manifests\*.json" | Where-Object {$_.Name -notlike '*.capture.json'} | ForEach-Object {Get-Content $_.FullName -Raw|ConvertFrom-Json} | Where-Object {$_.sha256 -eq $m.sha256 -and $_.status -eq 'complete'})
 if($jobs.Count -ne 1){throw 'Expected one completed job'}
 $j=$jobs[0]; $start=[long][math]::Floor([decimal]$j.summary.first_epoch); $end=[long][math]::Floor([decimal]$j.summary.last_epoch)+1
 $q=$dashboard.panels[0].targets[0]; $q.url="http://historical:9191/seconds?capture_id=$($j.id)&start=$start&end=$end"
 $body=@{from=([string]($start*1000));to=([string]($end*1000));queries=@($q)}|ConvertTo-Json -Depth 15
 $r=Invoke-RestMethod http://127.0.0.1:3001/api/ds/query -Method Post -Headers $headers -ContentType application/json -Body $body
 $frame=$r.results.A.frames[0]
 if(-not $frame){throw 'No Grafana frame'}
 $idx=-1; for($i=0;$i -lt $frame.schema.fields.Count;$i++){if($frame.schema.fields[$i].name -eq 'packets'){$idx=$i}}
 if($idx -lt 0){throw 'No packet field'}
 $sum=($frame.data.values[$idx]|Measure-Object -Sum).Sum
 if($sum -ne $j.summary.packets){throw 'Grafana total mismatch'}
 [pscustomobject]@{fixture=$m.id;points=$frame.data.values[$idx].Count;packets=$sum}|ConvertTo-Json -Compress
}
