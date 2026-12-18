# SoSkills

[简体中文](README.zh-CN.md) · [Documentation](https://soskills.sohophp.app/)

Independent skills for Codex, OpenCode, Claude Code, GitHub Copilot, Gemini CLI, Cursor, Kiro, Amp, Cline, Kimi Code CLI, Warp, Zed, Qwen Code, Trae, Trae CN, Windsurf, Goose, Kilo Code. Each folder in `skills/` contains its own instructions, data, scripts, reference material and bilingual guides. No runtime package downloads.

| Skill | Purpose |
| --- | --- |
| [ASVS Guidance](skills/asvs-guidance/README.md) | Select design requirements and acceptance criteria for a web feature. |
| [ASVS Compliance](skills/asvs-compliance/README.md) | Track evidence and export an acceptance register. No automatic certification. |
| [Visual Polish](skills/visual-polish/README.md) | Review and refine existing web, desktop, mobile and HTML email interfaces. |

## Quick start

Linux, macOS or WSL with Git and Python 3.9+. Install all skills once. If already cloned, run the part after &&.

```sh
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills && python3 ~/SoSkills/soskills.py install --all
```

Open a new Codex session. Send one example at a time. Claude Code uses / instead of $.

```text
$asvs-guidance
```

Add your feature request. No level or chapter needed.

```text
$asvs-guidance Implement admin sign-in.
```

Generate report.md under ~/asvs-reports/. Without evidence all 253 L2 items remain pending.

```text
$asvs-compliance
```

```text
$visual-polish Review the attached screen without editing files.
```

## Update installed skills

```sh
git -C ~/SoSkills pull --ff-only && python3 ~/SoSkills/soskills.py update --all
```

## Uninstall all skills and keep reports

```sh
python3 ~/SoSkills/soskills.py uninstall --all
```

For one skill replace --all with asvs-guidance, asvs-compliance or visual-polish.

## Contribute and publish

Read [the maintainer guide](CONTRIBUTING.md) to add a skill, test changes and deploy the static site to Cloudflare Workers. Each ASVS directory includes attribution and CC BY-SA 4.0 terms in `scripts/NOTICE.md`. This is an independent project.

### Choose your agent

Use the shared location unless a dedicated path is needed. Example for Claude Code below. Keep the same --agent for updates and removal. Doctor checks local files, not live client discovery.

```sh
python3 soskills.py agents
python3 soskills.py doctor
python3 soskills.py install --agent claude asvs-guidance --dry-run
python3 soskills.py install --agent claude asvs-guidance
```
