<#
Usage examples (run from repo root):

# 1) Use HTTPS remote (default)
PowerShell -ExecutionPolicy Bypass -File .\push_to_github.ps1 

# 2) Use explicit remote and branch
PowerShell -ExecutionPolicy Bypass -File .\push_to_github.ps1 -Remote 'https://github.com/sushmareddyid/testproject.git' -Branch 'main'

# 3) Use SSH remote
PowerShell -ExecutionPolicy Bypass -File .\push_to_github.ps1 -Remote 'git@github.com:sushmareddyid/testproject.git' -Branch 'main'

# 4) If you want the script to create the remote repo using gh CLI (must be installed and authenticated):
PowerShell -ExecutionPolicy Bypass -File .\push_to_github.ps1 -CreateRemoteWithGh
#>
param(
    [string]$Remote = 'https://github.com/sushmareddyid/testproject.git',
    [string]$Branch = 'main',
    [switch]$CreateRemoteWithGh
n)

function Require-Git {
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
        Write-Error "git is not available in PATH. Install Git for Windows: https://git-scm.com/download/win"
        exit 1
    }
}

function Run-GitPush {
    param($remoteUrl, $branch)

    if (-not (Test-Path .git)) {
        git init
        Write-Host "Initialized empty git repository"
    }

    git add -A

    # Create initial commit if none exists
    $hasHead = 0
    try { git rev-parse --verify HEAD > $null 2>&1; $hasHead = 1 } catch { $hasHead = 0 }

    if ($hasHead -eq 0) {
        git commit -m "chore: initial commit" || Write-Host "No changes to commit"
    } else {
        git commit -m "chore: update project" 2>$null || Write-Host "No new changes to commit"
    }

    # Add or set remote
    git remote add origin $remoteUrl 2>$null || git remote set-url origin $remoteUrl

    # Ensure branch name
    git branch -M $branch

    Write-Host "Pushing to $remoteUrl on branch $branch..."
    git push -u origin $branch
}

# Main
if ($CreateRemoteWithGh) {
    if (-not (Get-Command gh -ErrorAction SilentlyContinue)) {
        Write-Error "gh CLI not found. Install and authenticate: https://cli.github.com/"
        exit 1
    }

    # Create repo and push using gh (gh will set origin and push)
    Write-Host "Creating remote repository via 'gh' and pushing..."
    gh repo create $Remote --source=. --remote=origin --push --confirm 2>&1 | Write-Host
    exit $LASTEXITCODE
}

Require-Git
Run-GitPush -remoteUrl $Remote -branch $Branch
