# ASVS Compliance

Organize review evidence by release and export an ASVS matrix, open items and a reproducible snapshot.

[SoSkills](https://soskills.sohophp.app/skills/asvs-compliance/) · v1.0.0

## Scope

Start with existing reports, approvals and design decisions for a specific release. L1 covers 70 items, L2 covers 253 and L3 covers 345. A chapter selection always stays a partial assessment.

The tool checks record completeness. It cannot authenticate evidence, inspect a live system or certify a release. Keep private reports outside the source tree. No automated pass decisions.

## Install

Use Python 3.9+ and Git in Linux, macOS or WSL. Run as your normal user. Clone once and skip the first command if you have the repository.

```bash
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills
cd ~/SoSkills
python3 soskills.py install asvs-compliance
python3 soskills.py list
```

Look for “installed”. A new Codex or OpenCode session in the same environment can discover the skill. For a manual install, copy just this skill folder with all its contents to the path below.

```text
~/.agents/skills/asvs-compliance/
```

## Use the skill

In Codex, paste the prompt below. In OpenCode, request the skill by name and provide the same task. Replace the example with your own scope.

```text
$asvs-compliance Use the attached approval and test reports for Store 1.4. Prepare an L2 chapter 7 register. Mark missing evidence pending. Export the matrix and follow-up list.
```

Run the example in a fresh directory. Edit ledger.json between init and report. Use pending, partial, failed, passed or na. All decisions except pending require reason and evidence. For passed and na, record the actual reviewer and date (YYYY-MM-DD). Keep the original IDs. Omit --chapters for full scope.

```bash
skill="$HOME/.agents/skills/asvs-compliance"
python3 "$skill/scripts/asvs.py" init ledger.json --project Store --revision 1.4 --level 2 --chapters 7
# Edit ledger.json before exporting reviewed results.
python3 "$skill/scripts/asvs.py" report ledger.json result-1
```

Open report.md, matrix.csv, follow-up.md and snapshot.json in result-1. Labels are Chinese and requirements are English. For a new review, choose a fresh output directory. Duplicate or missing IDs are rejected. The SHA-256 digest supports comparison, not proof of authenticity.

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

“external” or “modified” protects a manual install or local edits. Back up the entire directory outside ~/.agents/skills before reinstalling. If discovery fails, verify the active user and WSL distribution. For team defaults edit the source profile, then update.

```text
skills/asvs-compliance/references/profile.md
```
