Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Test-CommandExists {
  param([Parameter(Mandatory = $true)][string]$Name)
  return [bool](Get-Command $Name -ErrorAction SilentlyContinue)
}

function Get-OsName {
  try {
    Add-Type -AssemblyName System.Runtime.InteropServices
    $ri = [System.Runtime.InteropServices.RuntimeInformation]
    if ($ri::IsOSPlatform([System.Runtime.InteropServices.OSPlatform]::Windows)) { return 'windows' }
    if ($ri::IsOSPlatform([System.Runtime.InteropServices.OSPlatform]::Linux)) { return 'linux' }
    if ($ri::IsOSPlatform([System.Runtime.InteropServices.OSPlatform]::OSX)) { return 'macos' }
    return 'unknown'
  } catch {
    if ($env:OS -eq 'Windows_NT') { return 'windows' }
    return 'unknown'
  }
}

function Get-ShellName {
  # This script is PowerShell-specific.
  if ($PSVersionTable.PSEdition -eq 'Core') { return 'pwsh' }
  return 'powershell'
}

$hasGit = Test-CommandExists 'git'
$hasGh = Test-CommandExists 'gh'

$gitRoot = $null
if ($hasGit) {
  try { $gitRoot = (git rev-parse --show-toplevel 2>$null).Trim() } catch { $gitRoot = $null }
}

$ghAuthed = $null
if ($hasGh) {
  try {
    gh auth status *> $null
    $ghAuthed = ($LASTEXITCODE -eq 0)
  } catch {
    $ghAuthed = $false
  }
}

$obj = [ordered]@{
  shell = Get-ShellName
  os = Get-OsName
  is_wsl = $false
  cwd = (Get-Location).Path
  git = [ordered]@{
    present = $hasGit
    root = $gitRoot
  }
  gh = [ordered]@{
    present = $hasGh
    authed = $ghAuthed
  }
}

$obj | ConvertTo-Json -Depth 5

