# 视觉规范优化

审查和优化网页、桌面软件、手机应用与 HTML 邮件的视觉呈现，保留品牌与原有交互。

[SoSkills](https://soskills.sohophp.app/zh/skills/visual-polish/) · v1.0.0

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
$visual-polish 优化 HTML 邮件模板在图片关闭和暗色模式下的表现，保留所有链接并说明实测客户端。
```

## 指定范围与输出

```text
$visual-polish 直接修改手机结算页源码，保留文案和金额，检查大字号与键盘遮挡，整理可复用的间距规范。
```

按优先级列出问题，按需修改，说明前后证据和待验证项。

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

提供截图、设计稿或源码。从主任务出发，检查层级、密度、字体、颜色、图标与交互状态。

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

白底示例的对比度从约 4.48 提升到 5.74。按未取整的数值比较，仅针对输入色对。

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
