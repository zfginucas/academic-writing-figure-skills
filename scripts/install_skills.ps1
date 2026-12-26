param(
    [switch]$AllHarnesses,
    [string]$TargetDir = "$HOME\.agents\skills"
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$SkillsSrc = Join-Path $RepoRoot "skills"

$Targets = @($TargetDir)
if ($AllHarnesses) {
    $Targets += @(
        "$HOME\.claude\skills",
        "$HOME\.codex\skills"
    )
}

$SkillDirs = Get-ChildItem -Path $SkillsSrc -Directory
foreach ($destRoot in ($Targets | Select-Object -Unique)) {
    New-Item -ItemType Directory -Force -Path $destRoot | Out-Null
    foreach ($sd in $SkillDirs) {
        $dst = Join-Path $destRoot $sd.Name
        if (Test-Path $dst) {
            Remove-Item -Recurse -Force $dst
        }
        Copy-Item -Recurse -Force $sd.FullName $dst
        Write-Host "[INSTALLED] $($sd.Name) -> $dst"
    }
}
Write-Host "`nDone! Installed $($SkillDirs.Count) skill(s) to $($Targets.Count) target directory(ies)."
