# ASVS 开发指导

将功能需求转成设计决策和验收条件，每项都能回查 OWASP 条文。

[SoSkills](https://soskills.sohophp.app/zh/skills/asvs-guidance/) · v1.3.0

## 首次安装

在 Linux、macOS 或 WSL 终端运行，需要 Git 和 Python 3.9+。已克隆时只执行 && 后半段。

```bash
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills && python3 ~/SoSkills/soskills.py install asvs-guidance
```

安装后在同一环境打开新的 Agent 会话。

## 只输入技能名

只需发送下面这一行。默认采用 L2，先给建议，不修改代码。

```text
$asvs-guidance
```

优先根据当前功能给出最多 5 条建议，没有上下文时从通用 Web 应用开始。加上开发需求后，自动在实现中应用相应指导。

## 加一句需求

任选一条发送，不用指定等级或章节。

```text
$asvs-guidance 实现后台管理员登录功能。
```

```text
$asvs-guidance 为 PHP 7.2 和 Twig 设计文件上传表单，保留现有依赖。
```

## 指定范围与输出

```text
$asvs-guidance 为 PHP 7.2 后台设计退出登录功能，采用 L2 第 7 章。分开说明共享服务和站点配置的责任，并列出需保留的证据。
```

输出包含版本编号、中文要求、设计决定、预期行为和证据清单。

## 更新

```bash
git -C ~/SoSkills pull --ff-only && python3 ~/SoSkills/soskills.py update asvs-guidance
```

旧版会备份到技能目录之外。

## 卸载

```bash
python3 ~/SoSkills/soskills.py uninstall asvs-guidance
```

保留报告并显示备份路径。移除共享副本会影响所有使用它的客户端。

## 能力范围

适合设计和编码阶段。内置 ASVS 5.0.0 的 345 条要求，默认 L2（含 L1）。可按章节、条目或英文关键词缩小范围。

设计建议不能证明部署符合要求。关键词命中不代表条目适用。查询目录不会扫描仓库、联网或改写代码。

## 按场景试用

选好 Agent 和场景后，复制命令即可预览，不写文件。

```bash
skill="$HOME/.agents/skills/asvs-guidance"
python3 "$skill/scripts/asvs.py" recommend --profile web --level 2
```

## 进阶命令行示例

12 个场景可组合。重复使用 --profile 可交替取条并去重。用 list 查询完整编号，或加 --json 导出结构化结果。

```bash
skill="$HOME/.agents/skills/asvs-guidance"
python3 "$skill/scripts/asvs.py"
python3 "$skill/scripts/asvs.py" profiles
python3 "$skill/scripts/asvs.py" recommend --profile login --profile admin --limit 6
python3 "$skill/scripts/asvs.py" list --section v5.0.0-7.4.1 --json
```

详细示例

```bash
skill="$HOME/.agents/skills/asvs-guidance"
python3 "$skill/scripts/asvs.py" list --level 2 --section 7.4
```

无结果时去掉 --term 或扩大范围。没有命中不能视为豁免。需要验收台账时可另装 ASVS Compliance。

## Agent 兼容性

Codex 和 OpenCode 推荐共享目录。指定客户端时，安装、更新、卸载均带 --agent ID。可以多次指定。相同路径的 Agent 共用一份，移除共享副本会影响所有读取它的客户端。

```text
shared     Shared           ~/.agents/skills
codex      Codex            ~/.agents/skills
opencode   OpenCode         ~/.config/opencode/skills
claude     Claude Code      ~/.claude/skills
copilot    GitHub Copilot   ~/.copilot/skills
gemini     Gemini CLI       ~/.gemini/skills
cursor     Cursor           ~/.cursor/skills
kiro       Kiro             ~/.kiro/skills
amp        Amp              ~/.config/agents/skills
cline      Cline            ~/.agents/skills
kimi-code-cli Kimi Code CLI    ~/.agents/skills
warp       Warp             ~/.agents/skills
zed        Zed              ~/.agents/skills
qwen-code  Qwen Code        ~/.qwen/skills
trae       Trae             ~/.trae/skills
trae-cn    Trae CN          ~/.trae-cn/skills
windsurf   Windsurf         ~/.codeium/windsurf/skills
goose      Goose            ~/.config/goose/skills
kilo       Kilo Code        ~/.kilo/skills
```

仅针对本地技能目录。发现和执行取决于客户端版本、工作区信任及脚本权限。WSL 与 Windows 的主目录独立，云端代理可能需另行导入。不能运行 Python 时可读取目录内的标准数据，以文本形式回答。

## 常见问题

```bash
cd ~/SoSkills
python3 soskills.py agents
python3 soskills.py doctor asvs-guidance
python3 soskills.py install asvs-guidance --dry-run
```

external 或 modified 表示已有手动安装或本地修改。请将整个目录备份到 ~/.agents/skills 之外再安装。若未识别，确认当前用户与 WSL 发行版。定制团队约定时请修改源码里的配置后再更新。

```text
skills/asvs-guidance/references/profile.md
```
