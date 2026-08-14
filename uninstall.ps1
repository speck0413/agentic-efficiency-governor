param(
    [ValidateSet("global", "workspace")][string]$Scope,
    [string]$Workspace,
    [switch]$Apply
)

$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Arguments = @("$Root\scripts\manage-install.py", "uninstall")
if ($Scope) { $Arguments += @("--scope", $Scope) }
if ($Workspace) { $Arguments += @("--workspace", $Workspace) }
if ($Apply) { $Arguments += "--apply" }
& py -3 @Arguments
exit $LASTEXITCODE
