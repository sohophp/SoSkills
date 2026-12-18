# SoSkills

[English](README.md) · [中文文档](https://soskills.sohophp.app/zh/)

为 Codex、OpenCode、Claude Code、GitHub Copilot、Gemini CLI、Cursor、Kiro、Amp、Cline、Kimi Code CLI、Warp、Zed、Qwen Code、Trae、Trae CN、Windsurf、Goose 和 Kilo Code 提供独立技能。每项技能自带说明、脚本、离线数据和双语文档。无需修改各项目的 AGENTS.md。

| 技能 | 用途 |
| --- | --- |
| [ASVS 开发指导](skills/asvs-guidance/README.zh-CN.md) | 按功能选择设计要求和验收条件。 |
| [ASVS 证据验收](skills/asvs-compliance/README.zh-CN.md) | 汇总已有证据，导出矩阵和补证清单，不能自动认证。 |
| [视觉规范优化](skills/visual-polish/README.zh-CN.md) | 审查和优化现有网页、桌面软件、手机应用与 HTML 邮件。 |

## 快速开始

使用 Git 和 Python 3.9+，在 Linux、macOS 或 WSL 终端安装全部技能。已克隆时只运行 && 后半段。

```sh
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills && python3 ~/SoSkills/soskills.py install --all
```

打开新的 Codex 会话。每次发送一条示例。Claude Code 将 $ 换成 /。

```text
$asvs-guidance
```

加上开发需求即可自动应用指导，无需指定等级或章节。

```text
$asvs-guidance 实现后台管理员登录功能。
```

只输入技能名，在 ~/asvs-reports/ 下生成 report.md。无证据时 L2 全部 253 项待验收。

```text
$asvs-compliance
```

```text
$visual-polish 审查所附界面，不改文件。
```

## 更新已安装的技能

```sh
git -C ~/SoSkills pull --ff-only && python3 ~/SoSkills/soskills.py update --all
```

## 卸载全部技能，保留报告

```sh
python3 ~/SoSkills/soskills.py uninstall --all
```

单独操作时将 --all 替换为 asvs-guidance、asvs-compliance 或 visual-polish。

参考[维护指南](CONTRIBUTING.md)新增技能、构建文档和部署站点。ASVS 数据来源和 CC BY-SA 4.0 授权见各 ASVS 技能的 scripts/NOTICE.md。

### 按 Agent 安装

共享目录为默认值。已可识别时无须重复安装。Claude Code 用户可用以下示例。更新、卸载时沿用同一 --agent。doctor 只检查本地文件，不代表客户端实际加载成功。

```sh
python3 soskills.py agents
python3 soskills.py doctor
python3 soskills.py install --agent claude asvs-guidance --dry-run
python3 soskills.py install --agent claude asvs-guidance
```
