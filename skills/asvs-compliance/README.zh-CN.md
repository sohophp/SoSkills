# ASVS 证据验收

直接生成 Markdown 验收报告。按已有证据汇总，缺少证据的条目保留为待验收。

[SoSkills](https://soskills.sohophp.app/zh/skills/asvs-compliance/) · v1.3.0

## 首次安装

在 Linux、macOS 或 WSL 终端运行，需要 Git 和 Python 3.9+。已克隆时只执行 && 后半段。

```bash
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills && python3 ~/SoSkills/soskills.py install asvs-compliance
```

安装后在同一环境打开新的 Agent 会话。

## 只输入技能名

在 Agent 对话框发送下面这一行，直接生成报告。

```text
$asvs-compliance
```

默认在 ~/asvs-reports/ 的独立时间目录生成 report.md，直接打开返回的链接。未提供材料时，L2 全部 253 项待验收。指定台账时沿用其版本和范围。

## 加一句需求

任选一条发送，不用指定等级或章节。

```text
$asvs-compliance 根据附上的测试记录，生成登录功能验收报告。
```

```text
$asvs-compliance 使用附件 ledger.json 生成英文 Markdown 验收报告。
```

## 指定范围与输出

```text
$asvs-compliance 使用附件验收 Store 1.4，限定 L2 第 7 章，完整导出 Markdown、CSV 和快照。
```

报告包含状态统计、分章汇总、优先补证项和逐条记录。需要 CSV 和快照时再指定完整导出。

## 更新

```bash
git -C ~/SoSkills pull --ff-only && python3 ~/SoSkills/soskills.py update asvs-compliance
```

旧版会备份到技能目录之外。

## 卸载

```bash
python3 ~/SoSkills/soskills.py uninstall asvs-compliance
```

保留报告并显示备份路径。移除共享副本会影响所有使用它的客户端。

## 能力范围

用特定版本的现有报告、审批记录和设计说明建立台账。L1、L2、L3 分别包含 70、253、345 项。选择章节时只对所选范围出具记录。

工具校验记录完整性，无法核实证据真伪、检查线上系统或签发认证。请将私有材料保留在源码目录外，不自动判定通过。

## 按场景试用

选好 Agent 和场景后，复制命令即可预览，不写文件。

```bash
skill="$HOME/.agents/skills/asvs-compliance"
python3 "$skill/scripts/asvs.py" preview --profile web --level 2
```

## 进阶命令行示例

在项目目录运行第一条命令即可生成报告。第二条需要已有台账。preview 只预览，next 列出待办，compare 比较相同范围的台账。以下命令独立使用。

```bash
skill="$HOME/.agents/skills/asvs-compliance"
python3 "$skill/scripts/asvs.py"
python3 "$skill/scripts/asvs.py" md ledger.json --lang zh
python3 "$skill/scripts/asvs.py" preview --profile login --profile upload
python3 "$skill/scripts/asvs.py" next ledger.json
python3 "$skill/scripts/asvs.py" compare previous.json ledger.json
```

详细示例

```bash
skill="$HOME/.agents/skills/asvs-compliance"
python3 "$skill/scripts/asvs.py" init ledger.json --project Store --revision 1.4 --level 2 --chapters 7
# 编辑 ledger.json 后再导出复核结果。
python3 "$skill/scripts/asvs.py" report ledger.json result-1 --lang zh
```

result-1 包含 report.md、matrix.csv、follow-up.md、summary.json 和 snapshot.json。使用 --lang zh 或 --lang en 选择报告语言。条文保留英文原文。未通过优先列出。复验用新目录，不覆盖记录。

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
python3 soskills.py doctor asvs-compliance
python3 soskills.py install asvs-compliance --dry-run
```

external 或 modified 表示已有手动安装或本地修改。请将整个目录备份到 ~/.agents/skills 之外再安装。若未识别，确认当前用户与 WSL 发行版。定制团队约定时请修改源码里的配置后再更新。

```text
skills/asvs-compliance/references/profile.md
```
