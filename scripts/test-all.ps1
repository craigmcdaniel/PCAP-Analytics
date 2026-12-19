[CmdletBinding()]
param(
    [string]$ProcessorImage = 'osiris:qualification',
    [string]$HistoricalImage = 'thoth-pcap-history:0.1-dev',
    [string]$ResultsPath
)

$ErrorActionPreference = 'Stop'
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$testPath = (Resolve-Path (Join-Path $repoRoot 'tests')).Path
$testMount = "type=bind,source=$testPath,target=/tests,readonly"
$startedAt = [DateTimeOffset]::Now
$suiteWatch = [Diagnostics.Stopwatch]::StartNew()
$results = [System.Collections.Generic.List[object]]::new()
$runToken = [Guid]::NewGuid().ToString('N').Substring(0, 12)

foreach ($requiredImage in @($ProcessorImage, $HistoricalImage)) {
    # Docker Desktop can retain a Buildx provenance index that is runnable by tag
    # while image inspect by tag fails. Resolve the local immutable ID first.
    $imageId = @(& docker image ls --quiet --no-trunc --filter "reference=$requiredImage" | Select-Object -First 1)
    if ($imageId.Count -eq 0 -or -not $imageId[0]) {
        throw "Required test image is unavailable: $requiredImage"
    }
    & docker image inspect $imageId[0] *> $null
    if ($LASTEXITCODE -ne 0) {
        throw "Required test image cannot be inspected by immutable ID: $requiredImage ($($imageId[0]))"
    }
}

function Invoke-OsirisRegressionContainer {
    param(
        [string]$TestName,
        [string]$Image,
        [string[]]$DockerOptions,
        [string[]]$ContainerCommand
    )
    $containerName = "osiris-rh01-$runToken-$TestName"
    $common = @(
        'run', '--rm', '--name', $containerName,
        '--label', 'purpose=osiris-release-hardening-01',
        '--label', 'synthetic=true',
        '--network', 'none', '--cap-drop', 'ALL',
        '--security-opt', 'no-new-privileges',
        '--memory', '1g', '--cpus', '1.0'
    )
    $watch = [Diagnostics.Stopwatch]::StartNew()
    & docker @common @DockerOptions $Image @ContainerCommand
    $code = $LASTEXITCODE
    $watch.Stop()
    $results.Add([pscustomobject]@{
        name = $TestName
        container = $containerName
        exitCode = $code
        durationSeconds = [Math]::Round($watch.Elapsed.TotalSeconds, 3)
        skipped = 0
    })
}

$identityName = "osiris-rh01-$runToken-identity"
$identityArgs = @(
    'run', '--rm', '--name', $identityName,
    '--label', 'purpose=osiris-release-hardening-01',
    '--label', 'synthetic=true',
    '--network', 'none', '--entrypoint', 'id'
)
$pcapUid = (& docker @identityArgs $ProcessorImage '-u').Trim()
if ($LASTEXITCODE -ne 0 -or $pcapUid -notmatch '^\d+$') {
    throw 'Could not determine the non-root processor UID'
}
$pcapGid = (& docker @identityArgs $ProcessorImage '-g').Trim()
if ($LASTEXITCODE -ne 0 -or $pcapGid -notmatch '^\d+$') {
    throw 'Could not determine the processor group ID'
}

$unitTests = @('test_synthetic', 'test_conversations', 'test_http', 'test_temporal')
foreach ($testName in $unitTests) {
    $options = @('--mount', $testMount, '-e', 'PYTHONPATH=/app', '--entrypoint', 'python3')
    $command = @("/tests/$testName.py")
    Invoke-OsirisRegressionContainer -TestName $testName -Image $ProcessorImage -DockerOptions $options -ContainerCommand $command
}

$apiOptions = @(
    '--mount', $testMount,
    '--tmpfs', "/data:rw,nosuid,nodev,size=64m,uid=$pcapUid,gid=$pcapGid",
    '-e', 'PYTHONPATH=/app', '--entrypoint', 'sh'
)
$apiCommand = @('-c', 'python3 /app/pcap-processor.py & python3 /tests/test_api.py')
Invoke-OsirisRegressionContainer -TestName 'test_api' -Image $ProcessorImage -DockerOptions $apiOptions -ContainerCommand $apiCommand

$historyOptions = @('--mount', $testMount, '-e', 'PYTHONPATH=/app', '--entrypoint', 'python3')
$historyCommand = @('/tests/test_historical.py')
Invoke-OsirisRegressionContainer -TestName 'test_historical' -Image $HistoricalImage -DockerOptions $historyOptions -ContainerCommand $historyCommand

$suiteWatch.Stop()
$failures = @($results | Where-Object { $_.exitCode -ne 0 }).Count
$summary = [pscustomobject]@{
    startedAt = $startedAt.ToString('o')
    completedAt = [DateTimeOffset]::Now.ToString('o')
    processorImage = $ProcessorImage
    historicalImage = $HistoricalImage
    tests = $results
    passed = @($results | Where-Object { $_.exitCode -eq 0 }).Count
    failed = $failures
    skipped = 0
    durationSeconds = [Math]::Round($suiteWatch.Elapsed.TotalSeconds, 3)
}
$summary | ConvertTo-Json -Depth 5
if ($ResultsPath) {
    $summary | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $ResultsPath -Encoding utf8
}
if ($failures -gt 0) {
    throw "$failures regression test(s) failed"
}
