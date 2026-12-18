# 视觉规范优化

审查和优化网页、桌面软件、手机应用与 HTML 邮件，按任务验收或比较版本回归。

[SoSkills](https://soskills.sohophp.app/zh/skills/visual-polish/) · v2.0.0

## 首次安装

在 Linux、macOS 或 WSL 终端运行，需要 Git 和 Python 3.9+。已克隆时只执行 && 后半段。

```bash
git clone https://github.com/sohophp/SoSkills.git ~/SoSkills && python3 ~/SoSkills/soskills.py install visual-polish
```

安装后在同一环境打开新的 Agent 会话。

## 只输入技能名

附上界面，或指定一个组件。

```text
$visual-polish
```

默认只审查。目标不明确时，请指出一个页面及其主任务。

## 加一句需求

任选一条并提供要审查的界面。

```text
$visual-polish 从键盘用户的角度审查这个桌面对话框，不改文件。
```

```text
$visual-polish optimize 修改邮件模板，保留链接并复验图片关闭和暗色模式。标明实测客户端。
```

## 指定范围与输出

```text
$visual-polish regression 对比两版设置窗口。按相同缩放和数据重放键盘操作，区分已修、遗留、新增与缺测，生成离线报告。
```

先说明任务影响。按已声明的检查给出通过、有条件通过、不通过或证据不足。输出 report.json 和带原图标注的 report.html。

## 更新

```bash
git -C ~/SoSkills pull --ff-only && python3 ~/SoSkills/soskills.py update visual-polish
```

旧版会备份到技能目录之外。

## 卸载

```bash
python3 ~/SoSkills/soskills.py uninstall visual-polish
```

保留报告并显示备份路径。移除共享副本会影响所有使用它的客户端。

## 能力范围

支持自然语言或指定模式。review 只读审查，design 提炼规范，optimize 按授权修改并复验，acceptance 验收单版，regression 比较同条件的两个版本。

截图无法证明焦点顺序或触控范围。浏览器预览无法确认收件箱表现。未验证的环境会单独列出。

## 进阶命令行示例

离线比较两种不透明 sRGB 颜色。用引号包裹六位十六进制色值，根据适用标准选择 3、4.5（默认）或 7。

```bash
skill="$HOME/.agents/skills/visual-polish"
python3 "$skill/scripts/contrast.py" '#000000' '#FFFFFF' --minimum 7
```

详细示例

```bash
skill="$HOME/.agents/skills/visual-polish"
python3 "$skill/scripts/contrast.py" '#777777' '#FFFFFF' --after '#666666' '#FFFFFF'
```

白底示例的对比度从约 4.48 提升到 5.74。按未取整的数值比较，仅针对输入色对。 离线验收请按 references/evidence.md 准备已脱敏的实测输入。输出目录须为新目录，图片会嵌入报告。 python3 "$skill/scripts/audit.py" input.json output-dir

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

技能发现取决于客户端版本、工作区信任及脚本权限。WSL 与 Windows 的主目录独立。无法运行 Python 时仍可按内置参考审查界面。

## 常见问题

```bash
cd ~/SoSkills
python3 soskills.py agents
python3 soskills.py doctor visual-polish
python3 soskills.py install visual-polish --dry-run
```

external 或 modified 表示已有手动安装或本地修改。请将整个目录备份到 ~/.agents/skills 之外再安装。若未识别，确认当前用户与 WSL 发行版。定制团队约定时请修改源码里的配置后再更新。

```text
skills/visual-polish/references/profile.md
```
