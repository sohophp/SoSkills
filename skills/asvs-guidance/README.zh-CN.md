# ASVS 开发指导

将功能需求转成设计决策和验收条件，每项都能回查 OWASP 条文。

[SoSkills](https://soskills.sohophp.app/zh/skills/asvs-guidance/) · v1.0.0

## 能力范围

适合设计和编码阶段。内置 ASVS 5.0.0 的 345 条要求，默认 L2（含 L1）。可按章节、条目或英文关键词缩小范围。

设计建议不能证明部署符合要求。关键词命中不代表条目适用。查询目录不会扫描仓库、联网或改写代码。

## 安装

在 Linux、macOS 或 WSL 中用普通用户运行，需 Git 和 Python 3.9+。已克隆项目时跳过第一行。

```bash
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills
cd ~/SoSkills
python3 soskills.py install asvs-guidance
python3 soskills.py list
```

确认状态为 installed。在同一环境下新建 Codex 或 OpenCode 会话。手动安装时只需将本技能的整个目录复制到下方路径。

```text
~/.agents/skills/asvs-guidance/
```

## 使用方式

在 Codex 输入下方提示词。在 OpenCode 中按名称指定技能，并说明同样的任务。按实际需求替换示例范围。

```text
$asvs-guidance 为 PHP 7.2 后台设计退出登录功能，采用 L2 第 7 章。分开说明共享服务和站点配置的责任，并列出需保留的证据。
```

输出包含版本编号、中文要求、设计决定和证据清单。以下命令列出 7.4 节的英文原文。使用 --level 3 可包含 L3。

```bash
skill="$HOME/.agents/skills/asvs-guidance"
python3 "$skill/scripts/asvs.py" list --level 2 --section 7.4
```

无结果时去掉 --term 或扩大范围。没有命中不能视为豁免。需要验收台账时可另装 ASVS Compliance。

## 更新

进入源码目录，拉取更新并只升级本技能。旧版本备份保留在技能发现目录之外。

```bash
cd ~/SoSkills
git pull --ff-only
python3 soskills.py update asvs-guidance
```

## 卸载

```bash
cd ~/SoSkills
python3 soskills.py uninstall asvs-guidance
python3 soskills.py list
```

状态变为 absent。卸载会将受管副本移至终端显示的备份路径，保留报告和其他技能。手动安装时请自行将该目录移出 ~/.agents/skills。

## 常见问题

external 或 modified 表示已有手动安装或本地修改。请将整个目录备份到 ~/.agents/skills 之外再安装。若未识别，确认当前用户与 WSL 发行版。定制团队约定时请修改源码里的配置后再更新。

```text
skills/asvs-guidance/references/profile.md
```
