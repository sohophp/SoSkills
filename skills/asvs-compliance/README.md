# ASVS Compliance

Generate a Markdown acceptance report from existing evidence. Missing evidence stays pending.

[SoSkills](https://soskills.sohophp.app/skills/asvs-compliance/) · v1.3.0

## Install once

Use Git and Python 3.9+ in Linux, macOS or WSL. Already cloned? Run only the part after &&.

```bash
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills && python3 ~/SoSkills/soskills.py install asvs-compliance
```

Open a new agent session in the same environment.

## Just the name

Send this line in your agent. No extra instructions required.

```text
$asvs-compliance
```

Open report.md in a new folder under ~/asvs-reports/. Without evidence all 253 L2 items remain pending. A supplied ledger keeps its scope and release.

## Add a request

Pick one example. No level or chapter required.

```text
$asvs-compliance Use the attached QA results to report on sign-in.
```

```text
$asvs-compliance Use the attached ledger.json to create an English Markdown report.
```

## Specify scope or output

```text
$asvs-compliance Review Store 1.4 using the attached evidence for L2 chapter 7. Export the full bundle including CSV and snapshot.
```

The report includes totals, chapter summaries, priorities and individual records. Request a full export for CSV and snapshots.

## Update

```bash
git -C ~/SoSkills pull --ff-only && python3 ~/SoSkills/soskills.py update asvs-compliance
```

A backup is kept outside the skill directory.

## Uninstall

```bash
python3 ~/SoSkills/soskills.py uninstall asvs-compliance
```

Keeps reports and prints the backup path. Removing a shared copy affects every client that uses it.

## Scope

Start with existing reports, approvals and design decisions for a specific release. L1 covers 70 items, L2 covers 253 and L3 covers 345. A chapter selection always stays a partial assessment.

The tool checks record completeness. It cannot authenticate evidence, inspect a live system or certify a release. Keep private reports outside the source tree. No automated pass decisions.

## Try a scenario

From the installed folder, preview a profile without writing files.

```bash
skill="$HOME/.agents/skills/asvs-compliance"
python3 "$skill/scripts/asvs.py" preview --profile web --level 2
```

## Optional CLI examples

Run the first command from the project directory for a new report. The second requires an existing ledger. Preview writes nothing. Use next for open items and compare for matching scopes.

```bash
skill="$HOME/.agents/skills/asvs-compliance"
python3 "$skill/scripts/asvs.py" md --lang en
python3 "$skill/scripts/asvs.py" md ledger.json --lang en
python3 "$skill/scripts/asvs.py" preview --profile login --profile upload
python3 "$skill/scripts/asvs.py" next ledger.json
python3 "$skill/scripts/asvs.py" compare previous.json ledger.json
```

Detailed example

```bash
skill="$HOME/.agents/skills/asvs-compliance"
python3 "$skill/scripts/asvs.py" init ledger.json --project Store --revision 1.4 --level 2 --chapters 7
# Edit ledger.json before exporting reviewed results.
python3 "$skill/scripts/asvs.py" report ledger.json result-1 --lang en
```

Open report.md, matrix.csv, follow-up.md, summary.json and snapshot.json in result-1. Set --lang en or --lang zh for labels. Requirements retain the original English. Failed items come first. Use a fresh directory for each report.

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
