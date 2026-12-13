# ASVS Guidance

Turn a feature request into design decisions and acceptance criteria with traceable OWASP references.

[SoSkills](https://soskills.sohophp.app/skills/asvs-guidance/) · v1.3.0

## Install once

Use Git and Python 3.9+ in Linux, macOS or WSL. Already cloned? Run only the part after &&.

```bash
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills && python3 ~/SoSkills/soskills.py install asvs-guidance
```

Open a new agent session in the same environment.

## Just the name

Send this line for L2 guidance without editing code.

```text
$asvs-guidance
```

Get up to five recommendations for the current feature or a generic web app. Adding a development request applies the guidance during implementation.

## Add a request

Pick one example. No level or chapter required.

```text
$asvs-guidance Implement sign-in for the admin panel.
```

```text
$asvs-guidance Design a file upload form for PHP 7.2 and Twig. Keep existing dependencies.
```

## Specify scope or output

```text
$asvs-guidance Plan logout for a PHP 7.2 admin panel. Use L2 chapter 7. Separate shared service responsibilities from site configuration and list evidence to collect.
```

Expect versioned IDs, plain-language requirements, design choices, expected behavior and evidence to collect.

## Update

```bash
git -C ~/SoSkills pull --ff-only && python3 ~/SoSkills/soskills.py update asvs-guidance
```

A backup is kept outside the skill directory.

## Uninstall

```bash
python3 ~/SoSkills/soskills.py uninstall asvs-guidance
```

Keeps reports and prints the backup path. Removing a shared copy affects every client that uses it.

## Scope

Use this during design or implementation. Select relevant sections of the 345 bundled ASVS 5.0.0 requirements. Level 2 includes Level 1 and is the default. Narrow by chapter, section or English keyword.

It does not verify a deployment or grant compliance. A text match does not establish applicability. No repository scan, network request or code change occurs when you query the catalog.

## Try a scenario

From the installed folder, preview a profile without writing files.

```bash
skill="$HOME/.agents/skills/asvs-guidance"
python3 "$skill/scripts/asvs.py" recommend --profile web --level 2
```

## Optional CLI examples

Combine any of 12 profiles by repeating --profile. Suggestions alternate and deduplicate. Use list for exact IDs and --json for structured output.

```bash
skill="$HOME/.agents/skills/asvs-guidance"
python3 "$skill/scripts/asvs.py"
python3 "$skill/scripts/asvs.py" profiles
python3 "$skill/scripts/asvs.py" recommend --profile login --profile admin --limit 6
python3 "$skill/scripts/asvs.py" list --section v5.0.0-7.4.1 --json
```

Detailed example

```bash
skill="$HOME/.agents/skills/asvs-guidance"
python3 "$skill/scripts/asvs.py" list --level 2 --section 7.4
```

If a search is empty, remove --term or broaden the scope. A missing result is not an exemption. For an evidence register, install ASVS Compliance separately.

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
python3 soskills.py doctor asvs-guidance
python3 soskills.py install asvs-guidance --dry-run
```

“external” or “modified” protects a manual install or local edits. Back up the entire directory outside ~/.agents/skills before reinstalling. If discovery fails, verify the active user and WSL distribution. For team defaults edit the source profile, then update.

```text
skills/asvs-guidance/references/profile.md
```
