param(
    [ValidateSet("global", "workspace")][string]$Scope,
    [string]$Workspace,
    [ValidateSet("merge", "replace", "cancel")][string]$Conflict,
    [switch]$Apply
)

$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Arguments = @("$Root\scripts\manage-install.py", "install")
if ($Scope) { $Arguments += @("--scope", $Scope) }
if ($Workspace) { $Arguments += @("--workspace", $Workspace) }
if ($Conflict) { $Arguments += @("--conflict", $Conflict) }
if ($Apply) { $Arguments += "--apply" }
& py -3 @Arguments
exit $LASTEXITCODE
