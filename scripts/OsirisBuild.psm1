# Shared staging and Docker argument construction for local candidate builds.
function New-OsirisBuildContext {
    param([string]$Root, [string]$Context, [long]$Epoch)
    New-Item -ItemType Directory -Path $Context -Force | Out-Null
    Copy-Item (Join-Path $Root 'Dockerfile'), (Join-Path $Root '.dockerignore'), (Join-Path $Root 'apk-packages.lock.json') -Destination $Context
    New-Item -ItemType Directory -Path (Join-Path $Context 'scripts'), (Join-Path $Context 'app') -Force | Out-Null
    Copy-Item (Join-Path $Root 'scripts/install-locked-apks.py'), (Join-Path $Root 'scripts/normalize-image-timestamps.py') -Destination (Join-Path $Context 'scripts')
    Copy-Item (Join-Path $Root 'pcap-processor.py') -Destination (Join-Path $Context 'app/pcap-processor.py')
    Copy-Item (Join-Path $Root 'processor') -Destination (Join-Path $Context 'app/processor') -Recurse
    $date = [DateTimeOffset]::FromUnixTimeSeconds($Epoch).UtcDateTime
    Get-ChildItem $Context -Force -Recurse | ForEach-Object { $_.LastWriteTimeUtc = $date }
    (Get-Item $Context).LastWriteTimeUtc = $date
    $lines = Get-ChildItem $Context -File -Recurse | Sort-Object FullName | ForEach-Object {
        $relative = $_.FullName.Substring($Context.Length + 1).Replace('\','/')
        $hash = (Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
        "$relative $hash"
    }
    $sha = [Security.Cryptography.SHA256]::Create()
    try {
        [BitConverter]::ToString($sha.ComputeHash([Text.Encoding]::UTF8.GetBytes(($lines -join "`n")))).Replace('-','').ToLowerInvariant()
    } finally { $sha.Dispose() }
}

function Get-OsirisBuildArguments {
    param([string]$Context, [string]$Tag, [string]$Version, [string]$Revision,
          [string]$CommitDate, [long]$Epoch, [string]$ContextHash)
    @('buildx','build','--load','--provenance=false','--sbom=false','--pull','--no-cache',
      '--build-arg',"SOURCE_DATE_EPOCH=$Epoch",'--tag',$Tag,
      '--label','org.opencontainers.image.title=OSIRIS packet processor',
      '--label','org.opencontainers.image.description=Offline-capable packet capture processor',
      '--label','org.opencontainers.image.source=https://github.com/craigmcdaniel/PCAP-Analytics',
      '--label',"org.opencontainers.image.revision=$Revision",
      '--label',"org.opencontainers.image.version=$Version",
      '--label',"org.opencontainers.image.created=$CommitDate",
      '--label',"io.osiris.build-context.sha256=$ContextHash",$Context)
}
Export-ModuleMember -Function New-OsirisBuildContext, Get-OsirisBuildArguments
