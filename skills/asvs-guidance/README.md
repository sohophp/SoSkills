# ASVS Guidance

Turn a feature request into design decisions and acceptance criteria with traceable OWASP references.

[SoSkills](https://soskills.sohophp.app/skills/asvs-guidance/) · v1.0.0

## Scope

Use this during design or implementation. Select relevant sections of the 345 bundled ASVS 5.0.0 requirements. Level 2 includes Level 1 and is the default. Narrow by chapter, section or English keyword.

It does not verify a deployment or grant compliance. A text match does not establish applicability. No repository scan, network request or code change occurs when you query the catalog.

## Install

Use Python 3.9+ and Git in Linux, macOS or WSL. Run as your normal user. Clone once and skip the first command if you have the repository.

```bash
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills
cd ~/SoSkills
python3 soskills.py install asvs-guidance
python3 soskills.py list
```

Look for “installed”. A new Codex or OpenCode session in the same environment can discover the skill. For a manual install, copy just this skill folder with all its contents to the path below.

```text
~/.agents/skills/asvs-guidance/
```

## Use the skill

In Codex, paste the prompt below. In OpenCode, request the skill by name and provide the same task. Replace the example with your own scope.

```text
$asvs-guidance Plan logout for a PHP 7.2 admin panel. Use L2 chapter 7. Separate shared service responsibilities from site configuration and list evidence to collect.
```

Expect a table of versioned IDs, plain-language requirements, design choices and evidence to collect. The example below prints the original English wording for section 7.4. Use --level 3 to include L3.

```bash
skill="$HOME/.agents/skills/asvs-guidance"
python3 "$skill/scripts/asvs.py" list --level 2 --section 7.4
```

If a search is empty, remove --term or broaden the scope. A missing result is not an exemption. For an evidence register, install ASVS Compliance separately.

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

“external” or “modified” protects a manual install or local edits. Back up the entire directory outside ~/.agents/skills before reinstalling. If discovery fails, verify the active user and WSL distribution. For team defaults edit the source profile, then update.

```text
skills/asvs-guidance/references/profile.md
```
