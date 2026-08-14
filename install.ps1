param([switch]$Apply)

$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$Targets = @(
    Join-Path $HOME ".agents\skills",
    Join-Path $HOME ".claude\skills"
)

Write-Host "Planned public skill installation:"
Get-ChildItem (Join-Path $RepoRoot "skills") -Directory | ForEach-Object {
    $Skill = $_
    foreach ($TargetRoot in $Targets) {
        $Target = Join-Path $TargetRoot $Skill.Name
        Write-Host "$Target <= $($Skill.FullName)"
        if ($Apply) {
            New-Item -ItemType Directory -Force -Path $TargetRoot | Out-Null
            if (Test-Path $Target) {
                $Backup = "$Target.backup-$(Get-Date -Format yyyyMMddTHHmmssZ)"
                Move-Item $Target $Backup
            }
            Copy-Item $Skill.FullName $Target -Recurse
        }
    }
}

if ($Apply) {
    Write-Host "Public skills installed."
} else {
    Write-Host "Preview only. Re-run with -Apply to make these changes."
}

