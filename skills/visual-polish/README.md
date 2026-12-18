# Visual Polish

Review and refine existing websites, desktop software, mobile apps and HTML email while preserving brand and behavior.

[SoSkills](https://soskills.sohophp.app/skills/visual-polish/) · v1.0.0

## Install once

Use Git and Python 3.9+ in Linux, macOS or WSL. Already cloned? Run only the part after &&.

```bash
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills && python3 ~/SoSkills/soskills.py install visual-polish
```

Open a new agent session in the same environment.

## Just the name

Attach the screen or point to a component.

```text
$visual-polish
```

Get a read-only review. If the target is unclear, identify one screen and its main task.

## Add a request

Pick an example and attach the target.

```text
$visual-polish Review this desktop dialog for keyboard users. Leave files unchanged.
```

```text
$visual-polish Improve the HTML email template for blocked images and dark mode. Keep all links and disclose which clients you tested.
```

## Specify scope or output

```text
$visual-polish Fix the mobile checkout in the supplied source. Preserve wording and prices. Check large text and keyboard overlap, then document reusable spacing rules.
```

Expect prioritized findings, scoped edits where requested, before and after evidence, and remaining checks.

## Update

```bash
git -C ~/SoSkills pull --ff-only && python3 ~/SoSkills/soskills.py update visual-polish
```

A backup is kept outside the skill directory.

## Uninstall

```bash
python3 ~/SoSkills/soskills.py uninstall visual-polish
```

Keeps reports and prints the backup path. Removing a shared copy affects every client that uses it.

## Scope

Start with a screenshot, mockup or source. Identify the main task, then check hierarchy, density, typography, color, icons and interaction states in context.

A screenshot cannot establish focus order or hit areas. Browser previews cannot verify inbox rendering. Report untested environments separately.

## Optional CLI examples

Compare two opaque sRGB colors offline. Use quoted six-digit hex. Choose 3, 4.5 (default) or 7 according to the applicable criterion.

```bash
skill="$HOME/.agents/skills/visual-polish"
python3 "$skill/scripts/contrast.py" '#000000' '#FFFFFF' --minimum 7
```

Detailed example

```bash
skill="$HOME/.agents/skills/visual-polish"
python3 "$skill/scripts/contrast.py" '#777777' '#FFFFFF' --after '#666666' '#FFFFFF'
```

The example moves from about 4.48 to 5.74 on white. Comparisons use unrounded values. This only tests the given pair.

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

Discovery depends on client version, trust and script permissions. WSL and Windows have separate homes. Without Python, review the interface using the included references.

## Troubleshooting

```bash
cd ~/SoSkills
python3 soskills.py agents
python3 soskills.py doctor visual-polish
python3 soskills.py install visual-polish --dry-run
```

“external” or “modified” protects a manual install or local edits. Back up the entire directory outside ~/.agents/skills before reinstalling. If discovery fails, verify the active user and WSL distribution. For team defaults edit the source profile, then update.

```text
skills/visual-polish/references/profile.md
```
