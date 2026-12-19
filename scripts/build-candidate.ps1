[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$Tag,
    [string]$Version = '0.1.0-dev-rh01',
    [switch]$AllowDirty
)
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
Push-Location $root
try {
    $revision = (& git rev-parse HEAD).Trim()
    if (-not $AllowDirty) {
        $status = @(& git status --porcelain --untracked-files=all)
        if ($status.Count -gt 0) { throw 'Working tree is not clean. Commit first or pass -AllowDirty for a local experiment.' }
    }
    $commitDate = (& git show -s --format=%cI HEAD).Trim()
    $sourceDateEpoch = [DateTimeOffset]::Parse($commitDate).ToUnixTimeSeconds()
    & docker build --pull --no-cache --build-arg "SOURCE_DATE_EPOCH=$sourceDateEpoch" --tag $Tag --label "org.opencontainers.image.title=OSIRIS packet processor" --label "org.opencontainers.image.description=Offline-capable packet capture processor" --label "org.opencontainers.image.source=https://github.com/craigmcdaniel/PCAP-Analytics" --label "org.opencontainers.image.revision=$revision" --label "org.opencontainers.image.version=$Version" --label "org.opencontainers.image.created=$commitDate" .
    if ($LASTEXITCODE -ne 0) { throw "docker build failed with exit code $LASTEXITCODE" }
    $imageId = @(& docker image ls --quiet --no-trunc --filter "reference=$Tag" | Select-Object -First 1)
    if ($imageId.Count -eq 0 -or -not $imageId[0]) { throw "Candidate tag was not recorded locally: $Tag" }
    & docker image inspect $imageId[0] --format '{{.Id}} {{.Size}} {{.Config.User}}'
    if ($LASTEXITCODE -ne 0) { throw 'Candidate image inspection failed by immutable ID' }
}
finally { Pop-Location }
