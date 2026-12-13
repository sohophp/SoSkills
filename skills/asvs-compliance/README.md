# ASVS Compliance

Organize review evidence by release and export an ASVS matrix, open items and a reproducible snapshot.

[SoSkills](https://soskills.sohophp.app/skills/asvs-compliance/) · v1.2.0

## Scope

Start with existing reports, approvals and design decisions for a specific release. L1 covers 70 items, L2 covers 253 and L3 covers 345. A chapter selection always stays a partial assessment.

The tool checks record completeness. It cannot authenticate evidence, inspect a live system or certify a release. Keep private reports outside the source tree. No automated pass decisions.

## Recommended defaults

Invoke by name alone for a read-only L2 overview and evidence requests. On explicit creation, all 253 items start pending. Use a separate project for each site and environment.

```text
$asvs-compliance
```

Works independently. Provide the site and environment, release, and existing reports or approvals. An unspecified release cannot receive passed or not-applicable decisions.

## Try a scenario

From the installed folder, preview a profile without writing files.

```bash
skill="$HOME/.agents/skills/asvs-compliance"
python3 "$skill/scripts/asvs.py" preview --profile web --level 2
```

## Install

Use Python 3.9+ and Git in Linux, macOS or WSL. Run as your normal user. Clone once and skip the first command if you have the repository.

```bash
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills
cd ~/SoSkills
python3 soskills.py install asvs-compliance
python3 soskills.py list
```

Look for “installed”, then open a session in the same environment. For a manual install, copy this entire folder into the location below. Use doctor before adding another copy.

```text
~/.agents/skills/asvs-compliance/
```

## Agent compatibility

Shared is the default for Codex and OpenCode. Add --agent ID to every lifecycle command for a dedicated location. Repeat the flag for distinct locations. Targets with identical paths share one copy. Removing a shared copy affects every client that reads it.

```text
shared     Shared           ~/.agents/skills
codex      Codex            ~/.agents/skills
opencode   OpenCode         ~/.config/opencode/skills
claude     Claude Code      ~/.claude/skills
copilot    GitHub Copilot   ~/.copilot/skills
gemini     Gemini CLI       ~/.gemini/skills
cursor     Cursor           ~/.cursor/skills
kiro       Kiro             ~/.kiro/skills
amp        Amp              ~/.config/agents/skills
cline      Cline            ~/.agents/skills
kimi-code-cli Kimi Code CLI    ~/.agents/skills
warp       Warp             ~/.agents/skills
zed        Zed              ~/.agents/skills
qwen-code  Qwen Code        ~/.qwen/skills
trae       Trae             ~/.trae/skills
trae-cn    Trae CN          ~/.trae-cn/skills
windsurf   Windsurf         ~/.codeium/windsurf/skills
goose      Goose            ~/.config/goose/skills
kilo       Kilo Code        ~/.kilo/skills
```

These are local discovery paths. Support depends on client version, trust and script permissions. WSL and Windows have separate homes. A hosted agent may need its own import. If Python cannot run, use the bundled catalog for a text-only answer.

## Use the skill

Use $name in Codex or /name in Claude Code. Elsewhere ask the agent to use the skill by name. Adjust the example to your task.

```text
$asvs-compliance Use the attached approval and test reports for Store 1.4. Prepare an L2 chapter 7 register. Mark missing evidence pending. Export the matrix and follow-up list.
```

Run the example in a fresh directory. Edit ledger.json between init and report. Use pending, partial, failed, passed or na. All decisions except pending require reason and evidence. For passed and na, record the actual reviewer and date (YYYY-MM-DD). Keep the original IDs. Omit --chapters for full scope.

```bash
skill="$HOME/.agents/skills/asvs-compliance"
python3 "$skill/scripts/asvs.py" init ledger.json --project Store --revision 1.4 --level 2 --chapters 7
# Edit ledger.json before exporting reviewed results.
python3 "$skill/scripts/asvs.py" report ledger.json result-1 --lang en
```

Open report.md, matrix.csv, follow-up.md, summary.json and snapshot.json in result-1. Set --lang en or --lang zh for labels. Requirements retain the original English. Failed items come first. Use a fresh directory for each report.

## More examples

Logging includes data protection. At L1 only data protection contributes items, so prefer L2. Preview the scope without writing files. Use web alone for all chapters or combine narrower profiles. Replace preview with start and supply project and release when ready. The next command returns five open items ordered by failed, partial and pending, without private evidence. start prints a new path under ~/asvs-reports/ unless --out selects a fresh directory. Compare reviews of the same project, level and chapters to see changed fields. A new release never inherits approvals.

```bash
skill="$HOME/.agents/skills/asvs-compliance"
python3 "$skill/scripts/asvs.py" preview --profile login --profile upload
python3 "$skill/scripts/asvs.py" next ledger.json --limit 5
python3 "$skill/scripts/asvs.py" start --project Store --revision 1.4 --chapters 7 --out review-1
python3 "$skill/scripts/asvs.py" summary review-1/ledger.json
python3 "$skill/scripts/asvs.py" start --project Store --revision 1.5 --chapters 7 --out review-2
python3 "$skill/scripts/asvs.py" compare review-1/ledger.json review-2/ledger.json
```

## Update

From your checkout, pull the latest version and update this skill only. The installer saves the previous copy outside the discovery directory.

```bash
cd ~/SoSkills
git pull --ff-only
python3 soskills.py update asvs-compliance
```

## Uninstall

```bash
cd ~/SoSkills
python3 soskills.py uninstall asvs-compliance
python3 soskills.py list
```

The status becomes “absent”. Uninstall moves the managed copy to the backup path printed in the terminal. Reports and other skills stay in place. For a manual install, move the folder out of ~/.agents/skills yourself.

## Troubleshooting

```bash
cd ~/SoSkills
python3 soskills.py agents
python3 soskills.py doctor asvs-compliance
python3 soskills.py install asvs-compliance --dry-run
```

“external” or “modified” protects a manual install or local edits. Back up the entire directory outside ~/.agents/skills before reinstalling. If discovery fails, verify the active user and WSL distribution. For team defaults edit the source profile, then update.

```text
skills/asvs-compliance/references/profile.md
```
