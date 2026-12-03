#Requires -Version 5.1
param(
    [Parameter(Mandatory=$true)][string]$BackupFile,
    [string]$TargetDb,
    [switch]$SkipChecksum,
    [switch]$VerifyOnly
)
$command = @((Join-Path $PSScriptRoot 'db_archive.py'), 'restore', $BackupFile)
if ($TargetDb) { $command += $TargetDb }
if ($SkipChecksum) { $command += '--skip-checksum' }
if ($VerifyOnly) { $command += '--verify-only' }
& python @command
exit $LASTEXITCODE
