#requires -Version 5.1
[CmdletBinding()]
param(
    [Parameter(Mandatory, Position = 0)]
    [ValidatePattern('^[0-9a-fA-F]{7,40}$')]
    [string] $Commit
)

$ErrorActionPreference = 'Stop'
$utf8 = New-Object System.Text.UTF8Encoding($false)
$public = (Get-Item -LiteralPath $PSScriptRoot).FullName
$workspace = (Get-Item -LiteralPath (Join-Path $public '../..')).FullName
$source = Join-Path $workspace 'namma-space'
$snapshot = Join-Path $public 'snapshot'
$patch = Join-Path $public 'public-edits.patch'
$audit = Join-Path $public 'snapshot-grep.txt'
$archive = Join-Path $public ('snapshot-' + [guid]::NewGuid().ToString('N') + '.zip')

function Invoke-Git {
    & git @args
    if ($LASTEXITCODE -ne 0) { throw "Git failed with exit code $LASTEXITCODE." }
}

function Remove-SnapshotEntry([string] $Path) {
    $entry = Get-Item -LiteralPath $Path -Force
    if (($entry.FullName -ne $snapshot -and
         -not $entry.FullName.StartsWith($snapshot + '\', [StringComparison]::OrdinalIgnoreCase)) -or
        ($entry.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
        throw "Unsafe snapshot removal target: $($entry.FullName)"
    }
    if ($entry.PSIsContainer -and
        (Get-ChildItem -LiteralPath $entry.FullName -Recurse -Force -Attributes ReparsePoint | Select-Object -First 1)) {
        throw "Snapshot removal target contains a reparse point: $($entry.FullName)"
    }
    Remove-Item -LiteralPath $entry.FullName -Recurse -Force
}

function Get-ScanHits([string] $Pattern, [string[]] $Filters = @()) {
    Push-Location -LiteralPath $snapshot
    $previousEncoding = [Console]::OutputEncoding
    try {
        [Console]::OutputEncoding = $utf8
        & rg --no-config --color never --with-filename --line-number --ignore-case --sort path --hidden --no-ignore --max-columns 300 --max-columns-preview @Filters -e $Pattern .
        if ($LASTEXITCODE -gt 1) { throw "Snapshot scan failed with exit code $LASTEXITCODE." }
    } finally {
        [Console]::OutputEncoding = $previousEncoding
        Pop-Location
    }
}

foreach ($path in @($workspace, (Split-Path -Parent $public), $public)) {
    if ((Get-Item -LiteralPath $path -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) {
        throw "Snapshot workspace contains a reparse point: $path"
    }
}
if ($public -ne (Join-Path $workspace 'work\public') -or -not (Test-Path -LiteralPath $patch -PathType Leaf)) {
    throw 'Run this script from work/public with public-edits.patch beside it.'
}
Get-Command rg, tar.exe -ErrorAction Stop | Out-Null
$revision = Invoke-Git -C $source rev-parse --verify --end-of-options "$Commit^{commit}"
$paths = @('.gitattributes', '.gitignore', 'README.md', 'requirements.txt', 'docs', 'pipeline',
           'setup', 'test', 'viewer', 'team/measurements_template.json')
foreach ($name in (Invoke-Git -C $source ls-tree --name-only $revision)) {
    if ($name -match '^LICENSE(?:\.(?:md|txt))?$') { $paths += $name }
}
$entries = Invoke-Git -C $source -c core.quotePath=false ls-tree -r $revision -- @paths
if ($entries -match '^(120000|160000) ') { throw 'Archive inputs must not contain symlinks or submodules.' }

$private = 'dr[ -]?johnson|deep[ -]blending|siddhant|abhinav|status\.md|team[/\\]|u_instinct|gpt|claude|codex|todo|password|api[_-]?key|secret|ngrok|localtunnel|trycloudflare|localhost\.run|192\.168\.|c:[/\\]+users|/home/|mcarkade/namma-space|hostel[0-9]*|round[ _-]*1\b'
$extra = 'token|reports[/\\]|work[/\\]runs[/\\]|work[/\\]scratch[/\\]|/mnt/[a-z]/|tools-windows|127\.0\.0\.1|localhost'
$removed = @()

try {
    if (Test-Path -LiteralPath $snapshot) { Remove-SnapshotEntry $snapshot }
    New-Item -ItemType Directory -Path $snapshot | Out-Null
    Invoke-Git -C $source archive --format=zip "--output=$archive" $revision -- @paths
    & tar.exe -xf $archive -C $snapshot
    if ($LASTEXITCODE -ne 0) { throw "Archive extraction failed with exit code $LASTEXITCODE." }

    $before = @(Get-ScanHits "$private|$extra")
    Move-Item -LiteralPath (Join-Path $snapshot 'team/measurements_template.json') -Destination (Join-Path $snapshot 'docs/measurements_template.json')
    Remove-SnapshotEntry (Join-Path $snapshot 'team')

    $excludedDocs = @('docs/abstract.html', 'docs/capture_sop_photos.html', 'docs/proof_of_concept.html',
                      'docs/fig/heldout.jpg', 'docs/fig/viewer.jpg')
    $excludedDocs += 1..4 | ForEach-Object { "docs/fig/poc_$_.jpg" }
    foreach ($file in $excludedDocs) {
        $path = Join-Path $snapshot $file
        if (Test-Path -LiteralPath $path) { Remove-SnapshotEntry $path; $removed += $file }
    }
    foreach ($scene in (Get-ChildItem -LiteralPath (Join-Path $snapshot 'viewer/public/scenes') -Force)) {
        if ($scene.Name -cnotin @('index.json', 'test-house')) {
            Remove-SnapshotEntry $scene.FullName
            $removed += "viewer/public/scenes/$($scene.Name)"
        }
    }
    $scenesPath = Join-Path $snapshot 'viewer/public/scenes/index.json'
    $scenes = ConvertFrom-Json ([IO.File]::ReadAllText($scenesPath))
    $fixture = @($scenes | Where-Object { $_.id -ceq 'test-house' })
    if ($fixture.Count -ne 1) { throw 'The scene index must contain one test-house entry.' }
    if ($scenes.Count -ne 1) {
        [IO.File]::WriteAllText($scenesPath, (ConvertTo-Json -InputObject $fixture -Depth 10) + [Environment]::NewLine, $utf8)
    }

    foreach ($file in (Get-ChildItem -LiteralPath $snapshot -Recurse -File -Force)) {
        $relative = $file.FullName.Substring($snapshot.Length + 1).Replace('\', '/')
        if ($file.Length -gt 25000000 -and $relative -cne 'test/sample/R01_FF_CommonRoom.mp4') {
            Remove-SnapshotEntry $file.FullName
            $removed += $relative
        }
    }

    $previousCeiling = $env:GIT_CEILING_DIRECTORIES
    try {
        # Keep git apply from discovering the project repository above this export.
        $env:GIT_CEILING_DIRECTORIES = $public
        Invoke-Git -C $snapshot apply --check -- $patch
        Invoke-Git -C $snapshot apply -- $patch
    } finally {
        $env:GIT_CEILING_DIRECTORIES = $previousCeiling
    }

    if (-not (Get-ChildItem -LiteralPath $snapshot -File | Where-Object { $_.Name -match '^LICENSE(?:\.(?:md|txt))?$' })) {
        $license = @'
MIT License

Copyright (c) 2026 Team mcarkade

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
'@
        [IO.File]::WriteAllText((Join-Path $snapshot 'LICENSE'), ($license -replace "\r\n", "\n") + "\n", $utf8)
    }

    foreach ($file in @('docs/capture_sop.html', 'docs/licences.md', 'docs/measurements_template.json',
                       'test/sample/R01_FF_CommonRoom.mp4', 'test/sample/measurements.json',
                       'viewer/package.json', 'viewer/package-lock.json', 'viewer/public/scenes/test-house/nav.bin')) {
        if (-not (Test-Path -LiteralPath (Join-Path $snapshot $file) -PathType Leaf)) {
            throw "Missing public file: $file"
        }
    }
    $after = @(Get-ScanHits "$private|$extra")
    $unexpected = @(Get-ScanHits $private)
    $unexpected += @(Get-ScanHits 'token' @('--glob', '!viewer/src/pois.js'))
    $report = @("Source: $revision", '', 'Before edits (candidate files)') + $before +
              @('', 'Removed from candidate files') + $removed + @('', 'After edits') + $after
    [IO.File]::WriteAllLines($audit, [string[]] $report, $utf8)
    if ($unexpected.Count) { throw "Review $($unexpected.Count) unexpected search hits in $audit before committing." }

    Invoke-Git -C $snapshot init --template= -b round2
    Invoke-Git -C $snapshot -c core.autocrlf=false add --all
    foreach ($entry in ($entries -match '^100755 ')) {
        $relative = ($entry -split "\t", 2)[1]
        if (Test-Path -LiteralPath (Join-Path $snapshot $relative) -PathType Leaf) {
            Invoke-Git -C $snapshot update-index --chmod=+x -- $relative
        }
    }
    Invoke-Git -C $snapshot -c core.hooksPath=.git/no-hooks commit --no-gpg-sign --cleanup=verbatim -m 'Namma Space, Round 2'
    $head = Invoke-Git -C $snapshot rev-parse HEAD
    Write-Output "Snapshot: $head (source $revision)"
} finally {
    if (Test-Path -LiteralPath $archive -PathType Leaf) { Remove-Item -LiteralPath $archive -Force }
}
