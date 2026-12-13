# ASVS Guidance

Turn a feature request into design decisions and acceptance criteria with traceable OWASP references.

[SoSkills](https://soskills.sohophp.app/skills/asvs-guidance/) · v1.2.0

## Scope

Use this during design or implementation. Select relevant sections of the 345 bundled ASVS 5.0.0 requirements. Level 2 includes Level 1 and is the default. Narrow by chapter, section or English keyword.

It does not verify a deployment or grant compliance. A text match does not establish applicability. No repository scan, network request or code change occurs when you query the catalog.

## Recommended defaults

Invoke by name alone. Start with the current feature or a generic L2 web app. Get up to five starting points, applicability notes, design choices and evidence requests. No edits by default.

```text
$asvs-guidance
```

Works independently. Running the script without arguments also returns the starter list. Keep the IDs and expected results for acceptance. Recommendations do not establish a pass.

## Try a scenario

From the installed folder, preview a profile without writing files.

```bash
skill="$HOME/.agents/skills/asvs-guidance"
python3 "$skill/scripts/asvs.py" recommend --profile web --level 2
```

## Install

Use Python 3.9+ and Git in Linux, macOS or WSL. Run as your normal user. Clone once and skip the first command if you have the repository.

```bash
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills
cd ~/SoSkills
python3 soskills.py install asvs-guidance
python3 soskills.py list
```

Look for “installed”, then open a session in the same environment. For a manual install, copy this entire folder into the location below. Use doctor before adding another copy.

```text
~/.agents/skills/asvs-guidance/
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
$asvs-guidance Plan logout for a PHP 7.2 admin panel. Use L2 chapter 7. Separate shared service responsibilities from site configuration and list evidence to collect.
```

Expect a table of versioned IDs, plain-language requirements, design choices and evidence to collect. The example below prints the original English wording for section 7.4. Use --level 3 to include L3.

```bash
skill="$HOME/.agents/skills/asvs-guidance"
python3 "$skill/scripts/asvs.py" list --level 2 --section 7.4
```

If a search is empty, remove --term or broaden the scope. A missing result is not an exemption. For an evidence register, install ASVS Compliance separately.

## More examples

Combine any of 12 profiles by repeating --profile. Suggestions alternate and deduplicate. Use list for exact IDs and --json for structured output.

```bash
skill="$HOME/.agents/skills/asvs-guidance"
python3 "$skill/scripts/asvs.py"
python3 "$skill/scripts/asvs.py" profiles
python3 "$skill/scripts/asvs.py" recommend --profile login --profile admin --limit 6
python3 "$skill/scripts/asvs.py" list --section v5.0.0-7.4.1 --json
```

## Update

From your checkout, pull the latest version and update this skill only. The installer saves the previous copy outside the discovery directory.

```bash
cd ~/SoSkills
git pull --ff-only
python3 soskills.py update asvs-guidance
```

## Uninstall

```bash
cd ~/SoSkills
python3 soskills.py uninstall asvs-guidance
python3 soskills.py list
```

The status becomes “absent”. Uninstall moves the managed copy to the backup path printed in the terminal. Reports and other skills stay in place. For a manual install, move the folder out of ~/.agents/skills yourself.

## Troubleshooting

```bash
cd ~/SoSkills
python3 soskills.py agents
python3 soskills.py doctor asvs-guidance
python3 soskills.py install asvs-guidance --dry-run
```

“external” or “modified” protects a manual install or local edits. Back up the entire directory outside ~/.agents/skills before reinstalling. If discovery fails, verify the active user and WSL distribution. For team defaults edit the source profile, then update.

```text
skills/asvs-guidance/references/profile.md
```
