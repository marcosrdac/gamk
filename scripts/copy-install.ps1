[CmdletBinding()]
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [string] $Target
)

$ErrorActionPreference = 'Stop'
$SourceRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$TargetRoot = [System.IO.Path]::GetFullPath($Target)
if (-not (Test-Path -LiteralPath $TargetRoot)) {
    New-Item -ItemType Directory -Path $TargetRoot | Out-Null
}

# Minimal copy-only path: refuse known existing context; never migrate/overwrite it.
foreach ($relative in @('AGENTS.md', 'CLAUDE.md', 'GEMINI.md', '.cursorrules', '.ai')) {
    $candidate = Join-Path $TargetRoot $relative
    if (Test-Path -LiteralPath $candidate) {
        Write-Error "Copy install refused: existing project context at $candidate. No files were copied. Use scripts/install.ps1 plan '$TargetRoot' for migration-aware planning." -ErrorAction Continue
        exit 2
    }
}

foreach ($relative in @('.cursor/rules', '.github/instructions', '.cline/rules', '.roo/rules', '.windsurf/rules')) {
    $candidate = Join-Path $TargetRoot $relative
    if (Test-Path -LiteralPath $candidate) {
        Write-Error "Copy install refused: existing agent configuration at $candidate. No files were copied. Use scripts/install.ps1 plan '$TargetRoot' for migration-aware planning." -ErrorAction Continue
        exit 2
    }
}

$directories = @(
    # `skills` is only the container here. Project-owned skill packages are
    # added separately as `.ai/skills/<slug>/SKILL.md`, never as loose files.
    'decisions', 'forms', 'forms/answered',
    'analyses/closed/done', 'analyses/closed/wontdo',
    'logs', 'rules', 'skills', 'templates', 'wiki', 'work', 'work/next',
    'work/pool/backlog', 'work/pool/blocked', 'work/pool/ideas',
    'work/closed/done', 'work/closed/wontdo'
)

New-Item -ItemType Directory -Force -Path (Join-Path $TargetRoot '.ai') | Out-Null
foreach ($relative in $directories) {
    New-Item -ItemType Directory -Force -Path (Join-Path $TargetRoot (Join-Path '.ai' $relative)) | Out-Null
}

Copy-Item -LiteralPath (Join-Path $SourceRoot '.ai/templates/project/AGENTS.md') -Destination (Join-Path $TargetRoot 'AGENTS.md')
New-Item -ItemType Directory -Force -Path (Join-Path $TargetRoot '.ai/templates') | Out-Null
Copy-Item -LiteralPath (Join-Path $SourceRoot '.ai/templates/project/.ai/templates/work-item.md') -Destination (Join-Path $TargetRoot '.ai/templates/work-item.md')
Copy-Item -LiteralPath (Join-Path $SourceRoot '.ai/templates/project/.ai/templates/wiki-index.md') -Destination (Join-Path $TargetRoot '.ai/templates/wiki-index.md')
Copy-Item -LiteralPath (Join-Path $SourceRoot '.ai/templates/project/.ai/templates/wiki-topic-index.md') -Destination (Join-Path $TargetRoot '.ai/templates/wiki-topic-index.md')
Write-Output "Files copied into $TargetRoot"
Write-Output 'This minimal installer did not configure a global link or write a provenance manifest.'
Write-Output 'For global linking, provenance, broader conflict detection, or migration planning, use scripts/install.ps1.'
