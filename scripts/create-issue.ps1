param(
  [Parameter(Mandatory = $false)][Alias('h')][switch]$ShowHelp,
  [Parameter(Mandatory = $false)][ValidateSet('idea', 'feature-request', 'epic', 'story', 'task')][string]$Type,
  [Parameter(Mandatory = $false)][string]$Title,
  [Parameter(Mandatory = $false)][string]$Assignee,
  [Parameter(Mandatory = $false)][string]$Epic,
  [Parameter(Mandatory = $false)][string]$Description,
  [Parameter(Mandatory = $false)][string[]]$AcceptanceCriteria,
  [Parameter(Mandatory = $false)][string]$Repo,
  [Parameter(Mandatory = $false)][string]$State
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Write-Usage {
  @"
create-issue.ps1

Creates a GitHub issue using gh + an issue template, then applies governance labels.

Usage (PowerShell):
  .\scripts\create-issue.ps1 -Type story -Title "Add auth"
  .\scripts\create-issue.ps1 -Type epic -Title "Auth epic" -Repo owner/repo
  .\scripts\create-issue.ps1 -Type feature-request -Title "New feature"
  .\scripts\create-issue.ps1 -Type story -Title "X" -Assignee nsin08
  .\scripts\create-issue.ps1 -Type story -Title "X" -Epic 12 -Description "..." -AcceptanceCriteria "AC1","AC2"
  .\scripts\create-issue.ps1 -ShowHelp

Parameters:
  -Type   idea|feature-request|epic|story|task
  -Title  Issue title
  -Assignee  GitHub login (e.g., nsin08 or @nsin08)
  -Epic  Parent epic issue number (e.g., 12)
  -Description  Short description to inject into template placeholders
  -AcceptanceCriteria  One or more acceptance criteria strings
  -Repo   Optional (e.g., owner/repo). Defaults to current repo context.
  -State  Optional override: idea|approved. If omitted, defaults by type.
  -ShowHelp  Show help
"@ | Write-Output
}

function Assert-GhReady {
  if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
    throw "gh CLI not found. Install GitHub CLI: https://cli.github.com/"
  }
  gh --version *> $null
  gh auth status *> $null
  if ($LASTEXITCODE -ne 0) {
    throw "gh is not authenticated. Run: gh auth login"
  }
}

function Resolve-TemplateFile {
  param([Parameter(Mandatory = $true)][string]$Type)
  switch ($Type) {
    'idea' { return '01-idea.md' }
    'feature-request' { return '07-feature-request.md' }
    'epic' { return '02-epic.md' }
    'story' { return '03-story.md' }
    'task' { return '04-task.md' }
    default { throw "Unknown -Type '$Type'. Allowed: idea, feature-request, epic, story, task" }
  }
}

function Get-TemplateBody {
  param([Parameter(Mandatory = $true)][string]$TemplateFileName)

  $templatePath = Join-Path -Path (Join-Path -Path $PSScriptRoot -ChildPath '..') -ChildPath (Join-Path -Path '.github\ISSUE_TEMPLATE' -ChildPath $TemplateFileName)
  $templatePath = (Resolve-Path $templatePath).Path

  $raw = Get-Content -Path $templatePath -Raw
  if (-not $raw) { return '' }

  $lines = $raw -split "`r?`n"
  if ($lines.Count -ge 1 -and $lines[0].Trim() -eq '---') {
    $end = -1
    for ($i = 1; $i -lt $lines.Count; $i++) {
      if ($lines[$i].Trim() -eq '---') { $end = $i; break }
    }
    if ($end -ge 0 -and ($end + 1) -lt $lines.Count) {
      return (($lines[($end + 1)..($lines.Count - 1)]) -join "`n").Trim()
    }
  }

  return $raw.Trim()
}

function Apply-PromptFieldsToBody {
  param(
    [Parameter(Mandatory = $true)][string]$Body,
    [Parameter(Mandatory = $true)][string]$Type,
    [Parameter(Mandatory = $true)][string]$StateLabel,
    [Parameter(Mandatory = $false)][string]$AssigneeLogin,
    [Parameter(Mandatory = $false)][string]$Epic,
    [Parameter(Mandatory = $false)][string]$Description,
    [Parameter(Mandatory = $false)][string[]]$AcceptanceCriteria
  )

  $utc = (Get-Date).ToUniversalTime().ToString('o')
  $meta = "<!-- space_framework:create_issue type=$Type state_label=$StateLabel"
  if ($AssigneeLogin) { $meta += " assignee=$AssigneeLogin" }
  if ($Epic) { $meta += " epic=$Epic" }
  $meta += " created_at=$utc -->"

  $out = $meta + "`n`n" + $Body

  if ($Epic) {
    $out = $out -replace 'Parent:\s*#<!--\s*epic-id\s*-->', "Parent: #$Epic"
  }

  if ($Description) {
    $out = $out -replace '<!--\s*What needs to be done\?\s*-->', $Description
  }

  $ac = @()
  if ($AcceptanceCriteria) { $ac = @($AcceptanceCriteria) }
  if ($ac.Length -gt 0) {
    $items = @($ac | Where-Object { $_ -and $_.Trim() } | Select-Object -First 3)
    if ($items.Length -ge 1) { $out = $out -replace '(?m)^1\.\s*\[\s\]\s*$', ('1. [ ] ' + $items[0]) }
    if ($items.Length -ge 2) { $out = $out -replace '(?m)^2\.\s*\[\s\]\s*$', ('2. [ ] ' + $items[1]) }
    if ($items.Length -ge 3) { $out = $out -replace '(?m)^3\.\s*\[\s\]\s*$', ('3. [ ] ' + $items[2]) }
  }

  return $out
}

function Resolve-LabelsAndDefaultState {
  param(
    [Parameter(Mandatory = $true)][string]$Type,
    [Parameter(Mandatory = $false)][string]$State
  )

  $typeLabel = switch ($Type) {
    'idea' { 'type:idea' }
    'feature-request' { 'type:idea' }
    'epic' { 'type:epic' }
    'story' { 'type:story' }
    'task' { 'type:task' }
    default { throw "Unknown -Type '$Type'." }
  }

  $defaultState = switch ($Type) {
    'epic' { 'approved' }
    'story' { 'approved' }
    'task' { 'approved' }
    default { 'idea' }
  }

  $stateValue = if ($State) { $State } else { $defaultState }
  if ($stateValue -notin @('idea', 'approved')) {
    throw "Invalid -State '$stateValue'. Allowed: idea, approved"
  }

  $stateLabel = "state:$stateValue"

  return @($typeLabel, $stateLabel)
}

if ($ShowHelp) {
  Write-Usage
  exit 0
}

if (-not $Type -or -not $Title) {
  Write-Usage
  exit 2
}

Assert-GhReady

$template = Resolve-TemplateFile -Type $Type
$labels = Resolve-LabelsAndDefaultState -Type $Type -State $State

$repoArgs = @()
if ($Repo) { $repoArgs += @('--repo', $Repo) }
$assigneeArgs = @()
if ($Assignee) {
  $login = $Assignee.Trim()
  if ($login.StartsWith('@')) { $login = $login.Substring(1) }
  if ($login) { $assigneeArgs += @('--assignee', $login) }
}

Write-Output "Creating issue using template '$template'..."
$templateBody = Get-TemplateBody -TemplateFileName $template
$assigneeLogin = $null
if ($Assignee) { $assigneeLogin = $Assignee.Trim().TrimStart('@') }
$body = Apply-PromptFieldsToBody -Body $templateBody -Type $Type -StateLabel ($labels | Where-Object { $_ -like 'state:*' } | Select-Object -First 1) -AssigneeLogin $assigneeLogin -Epic $Epic -Description $Description -AcceptanceCriteria $AcceptanceCriteria
$tmp = [System.IO.Path]::GetTempFileName()
try {
  Set-Content -Path $tmp -Value $body -NoNewline
  $issueUrl = (gh issue create @repoArgs @assigneeArgs --title $Title --body-file $tmp).Trim()
} finally {
  Remove-Item -Path $tmp -Force -ErrorAction SilentlyContinue
}
if (-not $issueUrl) { throw "Failed to create issue (no URL returned by gh)." }

$issueNumber = (gh issue view @repoArgs $issueUrl --json number -q .number).Trim()
Write-Output "Created: $issueUrl (#$issueNumber)"

Write-Output ("Applying labels: " + ($labels -join ', '))
try {
  gh issue edit @repoArgs $issueUrl --add-label ($labels -join ',') *> $null
  Write-Output "Labels applied."
} catch {
  Write-Warning "Failed to apply labels automatically. Ensure labels exist in the repo: $($labels -join ', ')"
}

Write-Output "Done."
