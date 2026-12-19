[CmdletBinding()]
param(
    [string]$TagPrefix = 'osiris:rh02-a',
    [string]$Version = '0.1.0-dev-rh02-a',
    [string]$ResultsPath
)
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
Import-Module (Join-Path $PSScriptRoot 'OsirisBuild.psm1') -Force
Push-Location $root
$scratch = $null
try {
    $revision = (& git rev-parse HEAD).Trim()
    if ($LASTEXITCODE -ne 0) { throw 'Cannot determine source revision' }
    $commitDate = (& git show -s --format=%cI HEAD).Trim()
    if ($LASTEXITCODE -ne 0) { throw 'Cannot determine source date' }
    $epoch = [DateTimeOffset]::Parse($commitDate).ToUnixTimeSeconds()
    $scratch = Join-Path $env:TEMP ('osiris-rh02-a-' + [Guid]::NewGuid().ToString('N'))
    $builds = @()
    foreach ($index in 1..2) {
        $context = Join-Path $scratch "context-$index"
        $contextHash = New-OsirisBuildContext -Root $root -Context $context -Epoch $epoch
        $tag = "$TagPrefix-$index"
        $buildArgs = @(Get-OsirisBuildArguments -Context $context -Tag $tag -Version $Version -Revision $revision -CommitDate $commitDate -Epoch $epoch -ContextHash $contextHash)
        & docker @buildArgs
        if ($LASTEXITCODE -ne 0) { throw "Docker build $index failed: $LASTEXITCODE" }
        $image = & docker image inspect $tag --format '{{.Id}}|{{.Size}}|{{.Os}}/{{.Architecture}}|{{json .RootFS.Layers}}'
        if ($LASTEXITCODE -ne 0) { throw "Cannot inspect $tag" }
        $parts = $image -split '\|',4
        $builds += [pscustomobject]@{ tag=$tag; id=$parts[0]; sizeBytes=[long]$parts[1]; platform=$parts[2]; layers=$parts[3]; contextSha256=$contextHash; sourceRevision=$revision; sourceDateEpoch=$epoch }
    }
    $result = [pscustomobject]@{ schemaVersion=1; builds=$builds; imageIdsMatch=($builds[0].id -eq $builds[1].id); layerDigestsMatch=($builds[0].layers -eq $builds[1].layers); contextHashesMatch=($builds[0].contextSha256 -eq $builds[1].contextSha256) }
    $outputDir = Join-Path $root 'qualification'
    New-Item -ItemType Directory -Path $outputDir -Force | Out-Null
    if (-not $ResultsPath) { $ResultsPath = Join-Path $outputDir 'RH02-A-build-results.json' }
    $result | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $ResultsPath -Encoding UTF8
    $result | ConvertTo-Json -Depth 8
    if (-not $result.imageIdsMatch) { throw 'Candidate image IDs differ' }
} finally {
    if ($scratch -and (Test-Path $scratch)) { Remove-Item $scratch -Recurse -Force }
    Pop-Location
}
