# Interactive Windows setup for the maintainer. Does not publish or store tokens in this repo.
[CmdletBinding()]
param([switch]$Cloudflare)
$ErrorActionPreference = 'Stop'
Push-Location (Split-Path -Parent $PSScriptRoot)
try {
    $target = git remote get-url --push origin
    if ($LASTEXITCODE -ne 0 -or $target -notin @('https://github.com/sohophp/SoSkills.git','https://github.com/sohophp/SoSkills')) {
        throw 'Expected the SoSkills HTTPS remote. Check git remote -v before signing in.'
    }
    git ls-remote --exit-code origin refs/heads/master | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'Check GitHub connectivity and the local proxy.' }
    git config --local credential.https://github.com.username sohophp
    if ($LASTEXITCODE -ne 0) { throw 'Cannot configure the local checkout.' }
    git credential-manager github login --username sohophp --browser
    if ($LASTEXITCODE -ne 0) { throw 'Git Credential Manager login failed.' }
    git fetch origin master
    if ($LASTEXITCODE -ne 0) { throw 'Could not fetch master.' }
    git push --dry-run origin master
    if ($LASTEXITCODE -ne 0) { throw 'Check push access and local branch history.' }
    if ($Cloudflare) {
        npx.cmd --yes wrangler@4 login
        if ($LASTEXITCODE -ne 0) { throw 'Wrangler browser authorization failed.' }
        npx.cmd --yes wrangler@4 whoami
        if ($LASTEXITCODE -ne 0) { throw 'Could not verify Wrangler login.' }
    }
} finally {
    Pop-Location
}
