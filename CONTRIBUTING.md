# Maintaining SoSkills / 维护指南

## Add a skill / 新增技能

1. Create `skills/<id>/SKILL.md` with matching lowercase hyphenated name and a specific description. Keep runtime dependencies within that folder. 为新技能创建独立目录，名称需与元数据一致。
2. Add `skill.json` with id, version, order and category. Use the existing manifests as examples. Set a unique display order. 新增版本、排列顺序及分类。
3. Write `docs/en.json` and `docs/zh.json`. Provide name, summary, scope, limits, prompt, output, example, notes, defaults, starter, simple, detail, extra and commands as plain text. The example runs in a user shell with $skill pointing to the installed folder. Keep team preferences in `references/profile.md`. 中英文文档需包含上述字段，示例仅展示给用户。
4. Build and commit both generated README files with the sources. The site discovers the new directory automatically. Do not edit generated files by hand. 重新生成中英文说明，无需修改导航。
5. Run isolated tests. Keep all project evidence outside the public tree. 验收材料请勿提交。

```sh
python3 -B site/build.py
python3 -B -m unittest discover -s tests -v
python3 -m http.server 8080 --bind 127.0.0.1 --directory dist
```

## Publish from Git / 提交后自动发布

The production branch is `master`. Cloudflare Workers Builds runs the commands below from the repository root in order. A failing build or test prevents deployment. The GitHub integration is limited to this repository. Only push reviewed changes to production.

在 Windows 上首次使用 Git Credential Manager 时，在仓库根目录执行 `.\scripts\connect.ps1`。如需同时登录本机 Wrangler，使用 `.\scripts\connect.ps1 -Cloudflare`。脚本只做授权、拉取远端记录及推送预检，不发布。日常 Git 自动部署无需本地 Wrangler。WSL 和 Windows 分别管理本地凭据。

```sh
python3 -B site/build.py && python3 -B -m unittest discover -s tests -v
npx wrangler deploy
```

For routine changes, regenerate the guides, review the diff, stage only intended files, then commit and push. Check the commit in Workers Builds and confirm the live page. No browser file transfer is needed.

日常维护时先重新生成 README，核对修改并按需暂存，再推送。以下示例仅更新技能和文档。请根据实际修改选择路径。

```sh
git pull --ff-only
# Edit the skill or documentation here.
python3 -B site/build.py
python3 -B -m unittest discover -s tests -v
git add skills/ site/
git diff --cached --stat
git commit -m "Update skill guides"
git push origin master
```

## Local preview / 本地预览

Use a Cloudflare account with the active sohophp.app zone. Run from the repository root with Python 3.9+, Node 22+ and Wrangler 4. Only dist is served. Never put API tokens in the repository. The English homepage lives at / and simplified Chinese at /zh/. Cloudflare manages the custom domain through wrangler.jsonc.

在已托管 sohophp.app 的账号中部署。若该域名已有其他服务，请先确认归属，避免覆盖。仅发布 dist，不发布整个仓库。

```sh
python3 -B site/build.py
npx wrangler@4 login
npx wrangler@4 whoami
npx wrangler@4 deploy --dry-run
```

## Compatibility references / 兼容性参考

- [Agent Skills specification](https://agentskills.io/specification) · [Codex](https://developers.openai.com/codex/skills/) · [OpenCode](https://opencode.ai/docs/skills/)
- [Claude Code](https://code.claude.com/docs/en/skills) · [Copilot](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) · [Gemini CLI](https://geminicli.com/docs/cli/skills/) · [Cursor](https://cursor.com/docs/context/skills) · [Kiro](https://kiro.dev/docs/skills/) · [Amp](https://ampcode.com/manual)
- Design references: [OWASP security-guidance](https://github.com/OWASP/secure-agent-playbook/tree/main/plugins/code-security-skills/skills/security-guidance) and [ASVS Checklist](https://github.com/shenril/owasp-asvs-checklist). Recommendations are local editorial choices. Profile selection does not modify the ASVS level of any requirement.

- [Agent path registry](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) · Verify user-level discovery paths before adding targets. Run lifecycle tests for all aliases.
