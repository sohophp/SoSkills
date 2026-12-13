# SoSkills

[简体中文](README.zh-CN.md) · [Documentation](https://soskills.sohophp.app/)

Independent skills for Codex, OpenCode, Claude Code, GitHub Copilot, Gemini CLI, Cursor, Kiro, Amp, Cline, Kimi Code CLI, Warp, Zed, Qwen Code, Trae, Trae CN, Windsurf, Goose, Kilo Code. Each folder in `skills/` contains its own instructions, data, scripts, reference material and bilingual guides. No runtime package downloads.

| Skill | Purpose |
| --- | --- |
| [ASVS Guidance](skills/asvs-guidance/README.md) | Select design requirements and acceptance criteria for a web feature. |
| [ASVS Compliance](skills/asvs-compliance/README.md) | Track evidence and export an acceptance register. No automatic certification. |

## Install

Use Git and Python 3.9+ in Linux, WSL or macOS. Run as your normal user. Choose either ID or both.

```sh
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills
cd ~/SoSkills
python3 soskills.py install asvs-guidance asvs-compliance
python3 soskills.py list
```

Open a fresh agent session in the same environment. Ask for `$asvs-guidance` or `$asvs-compliance`. No project instructions are needed. Only named skills are managed in `~/.agents/skills/`. If you installed an earlier version manually or with ASVS Toolkit, back up and move that directory outside the skills directory first. The installer will not overwrite local edits or unrelated skills.

```sh
git pull --ff-only
python3 soskills.py update asvs-guidance
python3 soskills.py uninstall asvs-compliance
```

Updates and removal retain previous copies at the printed backup paths. Uninstall leaves reports intact. To use a single folder manually, copy it into your skills directory and move it out again to uninstall it.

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
