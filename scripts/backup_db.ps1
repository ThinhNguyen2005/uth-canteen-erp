#Requires -Version 5.1
param(
    [string]$DatabaseName,
    [string]$OutputPath,
    [switch]$ForceOffline
)
if ($ForceOffline) {
    Write-Error 'Sao lưu cần cơ sở dữ liệu Odoo đang chạy. Dùng restore_db.ps1 -VerifyOnly để kiểm tra gói có sẵn.'
    exit 1
}
$command = @((Join-Path $PSScriptRoot 'db_archive.py'), 'backup')
if ($OutputPath -and -not $DatabaseName) {
    Write-Error 'Chỉ định -DatabaseName khi dùng -OutputPath.'
    exit 1
}
if ($DatabaseName) { $command += $DatabaseName }
if ($OutputPath) { $command += $OutputPath }
& python @command
exit $LASTEXITCODE
