param(
  [Parameter(Mandatory = $false, Position = 0, ValueFromRemainingArguments = $true)]
  [string[]]$CommandLine
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Write-Usage {
  @"
space.ps1 (local agent command runner)

Run /commands locally with interactive prompts for missing mandatory fields.

Examples:
  .\scripts\space.ps1 '/create_issue type:story title:"Add login rate limiting" state:approved assignee:@nsin08'
  .\scripts\space.ps1 '/create_issue type:story title:"X" assignee:@me description:"..." ac:"AC1" ac:"AC2"'

Supported commands:
  /create_issue

Notes:
  - Uses GitHub CLI (gh). Requires: gh auth login
  - Uses repo templates under .github/ISSUE_TEMPLATE/
"@ | Write-Output
}

function Assert-GhReady {
  if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
    throw "gh CLI not found. Install GitHub CLI: https://cli.github.com/"
  }
  gh auth status *> $null
  if ($LASTEXITCODE -ne 0) {
    throw "gh is not authenticated. Run: gh auth login"
  }
}

function Tokenize-CommandLine {
  param([Parameter(Mandatory = $true)][string]$Text)

  $tokens = New-Object System.Collections.Generic.List[string]
  $current = New-Object System.Text.StringBuilder
  $inQuotes = $false

  for ($i = 0; $i -lt $Text.Length; $i++) {
    $ch = $Text[$i]

    if ($ch -eq '"') {
      $inQuotes = -not $inQuotes
      continue
    }

    if (-not $inQuotes -and [char]::IsWhiteSpace($ch)) {
      if ($current.Length -gt 0) {
        $tokens.Add($current.ToString())
        [void]$current.Clear()
      }
      continue
    }

    [void]$current.Append($ch)
  }

  if ($current.Length -gt 0) { $tokens.Add($current.ToString()) }
  return ,$tokens.ToArray()
}

function Normalize-Login {
  param([Parameter(Mandatory = $true)][string]$Login)
  $v = $Login.Trim()
  if ($v.StartsWith('@')) { $v = $v.Substring(1) }
  return $v
}

function Get-LabelSet {
  $labels = gh label list --limit 1000 --json name -q '.[].name'
  if ($LASTEXITCODE -ne 0) { throw "Failed to list labels (gh label list)." }
  return @($labels | ForEach-Object { $_.Trim() } | Where-Object { $_ })
}

function Ensure-Label {
  param(
    [Parameter(Mandatory = $true)][string]$Name,
    [Parameter(Mandatory = $true)][string]$Description,
    [Parameter(Mandatory = $true)][string]$Color,
    [Parameter(Mandatory = $true)][string[]]$Existing
  )

  if ($Existing -contains $Name) { return }

  $answer = Read-Host "Missing label '$Name'. Create it now? (y/N)"
  if ($answer -notin @('y', 'Y', 'yes', 'YES')) {
    throw "Missing required label '$Name'. Create it (gh label create) or relax mandatory label enforcement."
  }

  gh label create $Name --description $Description --color $Color *> $null
  if ($LASTEXITCODE -ne 0) { throw "Failed to create label '$Name'." }
}

function Get-TypeLabelMeta {
  param([Parameter(Mandatory = $true)][string]$Type)

  switch ($Type) {
    'idea' { return @{ name = 'type:idea'; color = 'fbca04'; description = 'Idea work item' } }
    'feature-request' { return @{ name = 'type:idea'; color = 'fbca04'; description = 'Idea work item' } }
    'epic' { return @{ name = 'type:epic'; color = '5319e7'; description = 'Epic work item' } }
    'story' { return @{ name = 'type:story'; color = '1d76db'; description = 'Story work item' } }
    'task' { return @{ name = 'type:task'; color = 'bfd4f2'; description = 'Task work item' } }
    default { throw "Unknown type '$Type'." }
  }
}

function Get-StateLabelMeta {
  param([Parameter(Mandatory = $true)][string]$State)
  switch ($State) {
    'idea' { return @{ name = 'state:idea'; color = 'c2e0c6'; description = 'Workflow state: idea' } }
    'approved' { return @{ name = 'state:approved'; color = '0e8a16'; description = 'Workflow state: approved' } }
    default { throw "Unsupported state '$State' (runner supports idea|approved for create_issue)." }
  }
}

function Run-CreateIssue {
  param([Parameter(Mandatory = $true)][string[]]$Tokens)

  $argsMap = @{}
  $ac = New-Object System.Collections.Generic.List[string]

  foreach ($t in $Tokens) {
    if (-not $t) { continue }
    $idx = $t.IndexOf(':')
    if ($idx -lt 0) { continue }

    $key = $t.Substring(0, $idx).Trim().ToLowerInvariant()
    $value = $t.Substring($idx + 1).Trim()

    if ($key -eq 'ac' -or $key -eq 'acceptance' -or $key -eq 'acceptancecriteria') {
      if ($value) { $ac.Add($value) }
      continue
    }

    $argsMap[$key] = $value
  }

  $type = $argsMap['type']
  $title = $argsMap['title']
  $state = $argsMap['state']
  $assignee = $argsMap['assignee']
  $description = $argsMap['description']
  $epic = $argsMap['epic']

  if (-not $type) { $type = Read-Host "Missing mandatory field 'type' (idea|feature-request|epic|story|task)" }
  if (-not $title) { $title = Read-Host "Missing mandatory field 'title'" }
  if (-not $assignee) { $assignee = Read-Host "Missing mandatory field 'assignee' (e.g., @nsin08 or @me)" }

  if (-not $state) {
    $defaultState = if ($type -in @('epic', 'story', 'task')) { 'approved' } else { 'idea' }
    $state = Read-Host "Missing mandatory field 'state' (default=$defaultState). Enter (idea|approved) or press Enter"
    if (-not $state) { $state = $defaultState }
  }

  $type = $type.Trim().ToLowerInvariant()
  $state = $state.Trim().ToLowerInvariant()

  if ($type -notin @('idea', 'feature-request', 'epic', 'story', 'task')) {
    throw "Invalid type '$type'. Allowed: idea, feature-request, epic, story, task"
  }
  if ($state -notin @('idea', 'approved')) {
    throw "Invalid state '$state'. Allowed: idea, approved"
  }

  $assigneeLogin = Normalize-Login -Login $assignee

  if (-not $description -and $type -in @('story', 'task')) {
    $description = Read-Host "Missing recommended field 'description'. Enter a one-liner (or leave blank)"
  }

  if ($epic) {
    $epic = $epic.Trim()
    if ($epic.StartsWith('#')) { $epic = $epic.Substring(1) }
  }

  $labels = Get-LabelSet
  $typeMeta = Get-TypeLabelMeta -Type $type
  $stateMeta = Get-StateLabelMeta -State $state
  Ensure-Label -Name $typeMeta.name -Description $typeMeta.description -Color $typeMeta.color -Existing $labels
  Ensure-Label -Name $stateMeta.name -Description $stateMeta.description -Color $stateMeta.color -Existing $labels

  $createIssuePath = Join-Path -Path $PSScriptRoot -ChildPath 'create-issue.ps1'
  $invokeArgs = @(
    '-Type', $type,
    '-Title', $title,
    '-State', $state,
    '-Assignee', $assigneeLogin
  )

  if ($epic) { $invokeArgs += @('-Epic', $epic) }
  if ($description) { $invokeArgs += @('-Description', $description) }
  if ($ac.Count -gt 0) { $invokeArgs += @('-AcceptanceCriteria', @($ac.ToArray())) }

  $output = & powershell -NoProfile -ExecutionPolicy Bypass -File $createIssuePath @invokeArgs 2>&1
  $text = ($output | Out-String)

  $urlMatch = [regex]::Match($text, 'https://github\.com/[^/\s]+/[^/\s]+/issues/\d+')
  if (-not $urlMatch.Success) { throw "Create succeeded but could not detect issue URL from output.`n$text" }

  $issueUrl = $urlMatch.Value
  Write-Output $text.TrimEnd()
  Write-Output "Verified URL: $issueUrl"

  $body = gh issue view $issueUrl --json body -q .body
  if ($LASTEXITCODE -ne 0) { throw "Failed to read issue body for verification." }
  $bodyText = (@($body) -join "`n")
  if ($bodyText -notmatch 'space_framework:create_issue') {
    Write-Warning "Issue body marker missing (expected '<!-- space_framework:create_issue ... -->')."
  }
}

if (-not $CommandLine -or $CommandLine.Count -eq 0) {
  $CommandLineText = Read-Host "Enter /command"
} else {
  $CommandLineText = ($CommandLine -join ' ')
}

$CommandLineText = $CommandLineText.Trim()
if (-not $CommandLineText -or $CommandLineText -in @('/help', 'help', '-h', '--help')) {
  Write-Usage
  exit 0
}

Assert-GhReady

$tokens = Tokenize-CommandLine -Text $CommandLineText
if ($tokens.Length -eq 0) { Write-Usage; exit 2 }

$command = $tokens[0]
$commandName = $command.Trim()
if ($commandName.StartsWith('/')) { $commandName = $commandName.Substring(1) }
$commandName = $commandName.ToLowerInvariant()

switch ($commandName) {
  'create_issue' { Run-CreateIssue -Tokens $tokens[1..($tokens.Length - 1)] }
  'create-issue' { Run-CreateIssue -Tokens $tokens[1..($tokens.Length - 1)] }
  default { throw "Unknown /command '$command'. Supported: /create_issue" }
}
