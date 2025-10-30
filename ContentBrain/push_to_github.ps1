# Set the working directory
$projectPath = "c:\Users\PARTH\Downloads\Vistara\Vistara Projects\ContentBrain"
Set-Location -Path $projectPath

# Configure Git if not already configured
if (-not (git config --global user.name)) {
    git config --global user.name "Parth Shinge"
    git config --global user.email "parthshinge@gmail.com"
}

# Initialize Git repository if not already initialized
if (-not (Test-Path -Path ".git")) {
    git init
}

# Add all files to staging
git add .

# Create initial commit
git commit -m "Initial commit: Setup ContentBrain project"

# Add GitHub repository as remote (if not already added)
$remoteUrl = git config --get remote.origin.url
if (-not $remoteUrl) {
    git remote add origin https://github.com/parthshinge/ContentBrain.git
}

# Rename branch to main
git branch -M main

# Push to GitHub
Write-Host "Pushing to GitHub..."
Write-Host "When prompted, use your GitHub username and Personal Access Token (PAT) as password"
git push -u origin main

Write-Host "If you encounter authentication issues, please ensure you've created a Personal Access Token (PAT) with 'repo' access at: https://github.com/settings/tokens"
