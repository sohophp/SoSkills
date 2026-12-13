# SoSkills

[English](README.md) · [中文文档](https://soskills.sohophp.app/zh/)

为 Codex、OpenCode、Claude Code、GitHub Copilot、Gemini CLI、Cursor、Kiro、Amp、Cline、Kimi Code CLI、Warp、Zed、Qwen Code、Trae、Trae CN、Windsurf、Goose 和 Kilo Code 提供独立技能。每项技能自带说明、脚本、离线数据和双语文档。无需修改各项目的 AGENTS.md。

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

### 按 Agent 安装

共享目录为默认值。已可识别时无须重复安装。Claude Code 用户可用以下示例。更新、卸载时沿用同一 --agent。doctor 只检查本地文件，不代表客户端实际加载成功。

```sh
python3 soskills.py agents
python3 soskills.py doctor
python3 soskills.py install --agent claude asvs-guidance --dry-run
python3 soskills.py install --agent claude asvs-guidance
```
