param([switch]$SkipAssets)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$module = Join-Path $root 'module'
$manifest = Join-Path $module 'manifest.json'
$zip = Join-Path $root 'xeneize-os.mochyymodule.zip'

if (-not $SkipAssets) {
    python (Join-Path $root 'tools\make_assets.py')
}

$json = Get-Content $manifest -Raw -Encoding UTF8 | ConvertFrom-Json

# Every local file named in the manifest must exist inside module/.
$paths = @($json.icon; $json.banner; $json.glass.shader; $json.font.regular; $json.font.bold)
foreach ($p in $paths) {
    if (-not $p) { continue }
    if (-not (Test-Path (Join-Path $module $p))) { throw "Falta el archivo del manifest: $p" }
}

if (Test-Path $zip) { Remove-Item $zip -Force }
Compress-Archive -Path (Join-Path $module '*') -DestinationPath $zip -CompressionLevel Optimal

Write-Host "Listo: $zip"
Get-Item $zip | Select-Object Name, Length
