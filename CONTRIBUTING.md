# Maintaining SoSkills / 维护指南

## Add a skill / 新增技能

1. Create `skills/<id>/SKILL.md` with matching lowercase hyphenated name and a specific description. Keep runtime dependencies within that folder. 为新技能创建独立目录，名称需与元数据一致。
2. Add `skill.json` with id, version, order and category. Use the existing manifests as examples. Set a unique display order. 新增版本、排列顺序及分类。
3. Write `docs/en.json` and `docs/zh.json`. Provide name, summary, scope, limits, prompt, output, example and notes as plain text. The example runs in a user shell with $skill pointing to the installed folder. Keep team preferences in `references/profile.md`. 中英文文档需包含上述字段，示例仅展示给用户。
4. Build and commit both generated README files with the sources. The site discovers the new directory automatically. Do not edit generated files by hand. 重新生成中英文说明，无需修改导航。
5. Run isolated tests. Keep all project evidence outside the public tree. 验收材料请勿提交。

```sh
python3 -B site/build.py
python3 -B -m unittest discover -s tests -v
python3 -m http.server 8080 --bind 127.0.0.1 --directory dist
```

## Workers deployment / 发布文档

Use a Cloudflare account with the active sohophp.app zone. Run from the repository root with Python 3.9+, Node 22+ and Wrangler 4. Only dist is served. Never put API tokens in the repository. The English homepage lives at / and simplified Chinese at /zh/. Cloudflare manages the custom domain through wrangler.jsonc.

在已托管 sohophp.app 的账号中部署。若该域名已有其他服务，请先确认归属，避免覆盖。仅发布 dist，不发布整个仓库。

```sh
python3 -B site/build.py
npx wrangler@4 login
npx wrangler@4 whoami
npx wrangler@4 deploy --dry-run
npx wrangler@4 deploy
```

Alternatively connect the GitHub repository through Workers Builds. Use master, build command `python3 -B site/build.py` and deploy command `npx wrangler@4 deploy`. Verify the root, /zh/, language links and a missing path (404) on https://soskills.sohophp.app after release.

也可通过 Workers Builds 连接 master 分支，构建和部署命令同上。发布后检查首页、语言切换、技能详情及 404 页面。
