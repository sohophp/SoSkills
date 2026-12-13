# ASVS 证据验收

按发布版本整理复核证据，导出 ASVS 验收矩阵、补证清单和记录快照。

[SoSkills](https://soskills.sohophp.app/zh/skills/asvs-compliance/) · v1.2.0

## 能力范围

用特定版本的现有报告、审批记录和设计说明建立台账。L1、L2、L3 分别包含 70、253、345 项。选择章节时只对所选范围出具记录。

工具校验记录完整性，无法核实证据真伪、检查线上系统或签发认证。请将私有材料保留在源码目录外，不自动判定通过。

## 默认推荐

只输入技能名，先显示 L2 范围和所需证据，默认不写文件。明确建档后，253 项从待验收开始。不同站点和环境各自建档。

```text
$asvs-compliance
```

可单独使用。请提供站点与环境、发布版本、现有测试或审批记录。无版本时可先整理证据，不得确认通过或不适用。

## 按场景试用

选好 Agent 和场景后，复制命令即可预览，不写文件。

```bash
skill="$HOME/.agents/skills/asvs-compliance"
python3 "$skill/scripts/asvs.py" preview --profile web --level 2
```

## 安装

在 Linux、macOS 或 WSL 中用普通用户运行，需 Git 和 Python 3.9+。已克隆项目时跳过第一行。

```bash
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills
cd ~/SoSkills
python3 soskills.py install asvs-compliance
python3 soskills.py list
```

确认状态为 installed，在同一环境下新建会话。手动安装时将技能目录完整复制到下方路径。增加第二份副本前先运行 doctor。

```text
~/.agents/skills/asvs-compliance/
```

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

## 使用方式

Codex 使用 $名称，Claude Code 使用 /名称。其他客户端可直接要求按名称调用。按实际任务调整示例。

```text
$asvs-compliance 使用已附的 Store 1.4 审批和测试报告，按 L2 第 7 章建立台账。缺少证据的条目标为待验收，导出矩阵和补证清单。
```

在空目录运行示例。init 后编辑 ledger.json，再执行 report。pending、partial、failed、passed、na 分别表示待验收、部分满足、未通过、已通过、不适用。除待验收外需填写 reason 和 evidence。通过和不适用还需实际复核人 reviewer 与日期 date（YYYY-MM-DD）。保留原始编号，去掉 --chapters 可选全量。

```bash
skill="$HOME/.agents/skills/asvs-compliance"
python3 "$skill/scripts/asvs.py" init ledger.json --project Store --revision 1.4 --level 2 --chapters 7
# 编辑 ledger.json 后再导出复核结果。
python3 "$skill/scripts/asvs.py" report ledger.json result-1 --lang zh
```

result-1 包含 report.md、matrix.csv、follow-up.md、summary.json 和 snapshot.json。使用 --lang zh 或 --lang en 选择报告语言。条文保留英文原文。未通过优先列出。复验用新目录，不覆盖记录。

## 更多用法

日志包含数据保护与日志两章，L1 仅有数据保护条目，建议选 L2。先用 preview 查看所选范围，不写文件。web 表示全部章节，其他场景可重复指定并取并集。确认后把 preview 换成 start，补上项目和版本。next 默认显示前 5 项，依次列出未通过、部分满足和待验收，不输出证据内容。 start 在 ~/asvs-reports/ 下创建唯一目录并打印路径，可用 --out 指定新目录。复验比较要求项目、等级与章节一致，列出状态和证据字段变化，不继承审批。

```bash
skill="$HOME/.agents/skills/asvs-compliance"
python3 "$skill/scripts/asvs.py" preview --profile login --profile upload
python3 "$skill/scripts/asvs.py" next ledger.json --limit 5
python3 "$skill/scripts/asvs.py" start --project Store --revision 1.4 --chapters 7 --out review-1
python3 "$skill/scripts/asvs.py" summary review-1/ledger.json
python3 "$skill/scripts/asvs.py" start --project Store --revision 1.5 --chapters 7 --out review-2
python3 "$skill/scripts/asvs.py" compare review-1/ledger.json review-2/ledger.json
```

## 更新

进入源码目录，拉取更新并只升级本技能。旧版本备份保留在技能发现目录之外。

```bash
cd ~/SoSkills
git pull --ff-only
python3 soskills.py update asvs-compliance
```

## 卸载

```bash
cd ~/SoSkills
python3 soskills.py uninstall asvs-compliance
python3 soskills.py list
```

状态变为 absent。卸载会将受管副本移至终端显示的备份路径，保留报告和其他技能。手动安装时请自行将该目录移出 ~/.agents/skills。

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
