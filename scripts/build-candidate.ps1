[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$Tag,
    [string]$Version = '0.1.0-dev-rh01',
    [switch]$AllowDirty
)
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
Import-Module (Join-Path $PSScriptRoot 'OsirisBuild.psm1') -Force
Push-Location $root
$scratch = $null
try {
    $revision = (& git rev-parse HEAD).Trim()
    if ($LASTEXITCODE -ne 0) { throw 'Cannot determine source revision' }
    if (-not $AllowDirty) {
        $status = @(& git status --porcelain --untracked-files=all)
        if ($LASTEXITCODE -ne 0 -or $status.Count -gt 0) { throw 'Working tree is not clean. Commit first or use -AllowDirty for a local experiment.' }
    }
    $commitDate = (& git show -s --format=%cI HEAD).Trim()
    if ($LASTEXITCODE -ne 0) { throw 'Cannot determine source date' }
    $epoch = [DateTimeOffset]::Parse($commitDate).ToUnixTimeSeconds()
    $scratch = Join-Path $env:TEMP ('osiris-build-candidate-' + [Guid]::NewGuid().ToString('N'))
    $context = Join-Path $scratch 'context'
    $contextHash = New-OsirisBuildContext -Root $root -Context $context -Epoch $epoch
    $buildArgs = @(Get-OsirisBuildArguments -Context $context -Tag $Tag -Version $Version -Revision $revision -CommitDate $commitDate -Epoch $epoch -ContextHash $contextHash)
    & docker @buildArgs
    if ($LASTEXITCODE -ne 0) { throw "Docker build failed: $LASTEXITCODE" }
    & docker image inspect $Tag --format '{{.Id}} {{.Size}} {{.Config.User}}'
    if ($LASTEXITCODE -ne 0) { throw 'Candidate image inspection failed' }
} finally {
    if ($scratch -and (Test-Path $scratch)) { Remove-Item $scratch -Recurse -Force }
    Pop-Location
}
