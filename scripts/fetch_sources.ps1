# Copyright (c) 2026 IETF Trust and the persons identified as authors of the code.
# All rights reserved. Licensed under the Revised BSD License (TLP 5.0 Section 4.c).
<#
.SYNOPSIS
    Verifies committed source/* CP/CPS snapshots against examples/SOURCE-MANIFEST.json
    and optionally downloads live upstream copies into source/_fetched/ for comparison.
#>
[CmdletBinding()]
param(
    [switch]$Fetch,
    [string]$Dest = "",
    [switch]$Overwrite
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$SourceDir = Join-Path $RepoRoot "source"
$ExamplesDir = Join-Path $RepoRoot "examples"
$ManifestPath = Join-Path $ExamplesDir "SOURCE-MANIFEST.json"
if ([string]::IsNullOrWhiteSpace($Dest)) {
    $Dest = Join-Path $SourceDir "_fetched"
}

$Manifest = Get-Content -Raw -Encoding UTF8 $ManifestPath | ConvertFrom-Json
$Failures = 0

Write-Host "=== Verifying Committed source/* Snapshots Against SOURCE-MANIFEST.json ==="
foreach ($Entry in $Manifest.vectors) {
    $SrcPath = Join-Path $SourceDir $Entry.source
    $VecPath = Join-Path $ExamplesDir $Entry.vector
    if (-not (Test-Path $SrcPath)) {
        Write-Error "MISSING: source/$($Entry.source)"
        $Failures++
        continue
    }
    $ActualHash = (Get-FileHash -Algorithm SHA256 -Path $SrcPath).Hash.ToLowerInvariant()
    if ($ActualHash -ne $Entry.source_sha256) {
        Write-Error "MISMATCH: source/$($Entry.source) ($ActualHash != $($Entry.source_sha256))"
        $Failures++
        continue
    }
    $VecDoc = Get-Content -Raw -Encoding UTF8 $VecPath | ConvertFrom-Json
    if ($VecDoc.state_digest_sha256 -ne $Entry.state_digest_sha256) {
        Write-Error "MISMATCH: examples/$($Entry.vector) state_digest_sha256"
        $Failures++
        continue
    }
    Write-Host "  OK: $($Entry.source) ($($ActualHash.Substring(0, 16))...)"
}

if ($Fetch) {
    New-Item -ItemType Directory -Force -Path $Dest | Out-Null
    $DestResolved = (Resolve-Path $Dest).Path
    $SourceResolved = (Resolve-Path $SourceDir).Path
    Write-Host "`n=== Fetching Upstream CP/CPS Sources Into $DestResolved ==="
    foreach ($Entry in $Manifest.vectors) {
        if (-not $Entry.direct_download_uri) {
            if ($Entry.repository_uri) {
                Write-Host "  PORTAL-ONLY: $($Entry.source) -> $($Entry.repository_uri)"
            } else {
                Write-Host "  LOCAL-ONLY:  $($Entry.source)"
            }
            continue
        }
        $OutPath = Join-Path $DestResolved $Entry.source
        if (($DestResolved -eq $SourceResolved) -and (Test-Path $OutPath) -and (-not $Overwrite)) {
            Write-Host "  SKIP (exists; pass -Overwrite to replace committed file): $OutPath"
            continue
        }
        try {
            Invoke-WebRequest -Uri $Entry.direct_download_uri -OutFile $OutPath -UseBasicParsing -Headers @{ "User-Agent" = "draft-plevy-lamps-rfc3647-json-source-verifier/1.0" }
            $FetchedHash = (Get-FileHash -Algorithm SHA256 -Path $OutPath).Hash.ToLowerInvariant()
            $Status = if ($FetchedHash -eq $Entry.source_sha256) { "EXACT-MATCH" } else { "UPSTREAM-UPDATED" }
            Write-Host "  ${Status}: $($Entry.source) (sha256=$($FetchedHash.Substring(0, 16))...)"
        } catch {
            Write-Warning "Network fetch failed for $($Entry.source): $($_.Exception.Message)"
        }
    }
}

if ($Failures -gt 0) { exit 1 }
