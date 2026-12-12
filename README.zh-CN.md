# SoSkills

[English](README.md) · [中文文档](https://soskills.sohophp.app/zh/)

为 Codex 与 OpenCode 提供独立技能。每项技能自带说明、脚本、离线数据和双语文档。无需修改各项目的 AGENTS.md。

| 技能 | 用途 |
| --- | --- |
| [ASVS 开发指导](skills/asvs-guidance/README.zh-CN.md) | 按功能选择设计要求和验收条件。 |
| [ASVS 证据验收](skills/asvs-compliance/README.zh-CN.md) | 汇总已有证据，导出矩阵和补证清单，不能自动认证。 |

## 快速安装

Linux、WSL 或 macOS 需 Git 和 Python 3.9+。使用普通用户，可只保留一个技能名。

```sh
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills
cd ~/SoSkills
python3 soskills.py install asvs-guidance asvs-compliance
python3 soskills.py list
```

在同一环境下新建会话，按名称使用 `$asvs-guidance` 或 `$asvs-compliance`。安装位置为当前用户的 `~/.agents/skills/`。如有旧版 ASVS Toolkit 或手动安装的同名目录，请先移出并备份。原有 security-guidance 不受影响。

```sh
git pull --ff-only
python3 soskills.py update asvs-guidance
python3 soskills.py uninstall asvs-compliance
```

升级和卸载会打印备份目录。卸载保留历史报告。手动安装时可复制单个技能文件夹，卸载时将其移出技能目录。

参考[维护指南](CONTRIBUTING.md)新增技能、构建文档和部署站点。ASVS 数据来源和 CC BY-SA 4.0 授权见每项技能的 scripts/NOTICE.md。
