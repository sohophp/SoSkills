# ASVS 证据验收

按发布版本整理复核证据，导出 ASVS 验收矩阵、补证清单和记录快照。

[SoSkills](https://soskills.sohophp.app/zh/skills/asvs-compliance/) · v1.0.0

## 能力范围

用特定版本的现有报告、审批记录和设计说明建立台账。L1、L2、L3 分别包含 70、253、345 项。选择章节时只对所选范围出具记录。

工具校验记录完整性，无法核实证据真伪、检查线上系统或签发认证。请将私有材料保留在源码目录外，不自动判定通过。

## 安装

在 Linux、macOS 或 WSL 中用普通用户运行，需 Git 和 Python 3.9+。已克隆项目时跳过第一行。

```bash
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills
cd ~/SoSkills
python3 soskills.py install asvs-compliance
python3 soskills.py list
```

确认状态为 installed。在同一环境下新建 Codex 或 OpenCode 会话。手动安装时只需将本技能的整个目录复制到下方路径。

```text
~/.agents/skills/asvs-compliance/
```

## 使用方式

在 Codex 输入下方提示词。在 OpenCode 中按名称指定技能，并说明同样的任务。按实际需求替换示例范围。

```text
$asvs-compliance 使用已附的 Store 1.4 审批和测试报告，按 L2 第 7 章建立台账。缺少证据的条目标为待验收，导出矩阵和补证清单。
```

在空目录运行示例。init 后编辑 ledger.json，再执行 report。pending、partial、failed、passed、na 分别表示待验收、部分满足、未通过、已通过、不适用。除待验收外需填写 reason 和 evidence。通过和不适用还需实际复核人 reviewer 与日期 date（YYYY-MM-DD）。保留原始编号，去掉 --chapters 可选全量。

```bash
skill="$HOME/.agents/skills/asvs-compliance"
python3 "$skill/scripts/asvs.py" init ledger.json --project Store --revision 1.4 --level 2 --chapters 7
# 编辑 ledger.json 后再导出复核结果。
python3 "$skill/scripts/asvs.py" report ledger.json result-1
```

在 result-1 中查看 report.md、matrix.csv、follow-up.md 和 snapshot.json。状态为中文，条文为英文。复验请使用新目录。缺号或重复编号会阻止导出。SHA-256 摘要用于比对，不能证明证据真实。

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

external 或 modified 表示已有手动安装或本地修改。请将整个目录备份到 ~/.agents/skills 之外再安装。若未识别，确认当前用户与 WSL 发行版。定制团队约定时请修改源码里的配置后再更新。

```text
skills/asvs-compliance/references/profile.md
```
