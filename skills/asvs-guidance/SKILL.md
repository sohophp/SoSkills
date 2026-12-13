---
name: asvs-guidance
description: Plan secure web features and select OWASP ASVS 5.0.0 design requirements for implementation. 在设计或实现 Web 功能、登录、权限、表单、文件、数据库、日志和 API 时，依据 OWASP ASVS 5.0.0 给出安全开发要求和验收标准。适用于 PHP、Twig、TypeScript。已有证据的验收交给 asvs-compliance。
---

# 安全开发指导

## Scenario selection / 场景选择

Match a named feature to a profile below. For combined features repeat --profile. Explain why the first choice fits and give one concrete acceptance outcome per suggestion. If the scope is ambiguous state one assumption and offer a narrower alternative. Preserve the user's explicit level and chapters.

web (Web app/网站) · login (Sign-in/登录) · session (Session/会话) · api (API/接口) · upload (Upload/上传) · form (Form/表单) · privacy (Privacy/隐私) · oauth (OAuth/联合登录) · admin (Admin/后台) · frontend (Browser UI/前端) · logging (Logging/日志) · access (Access control/权限)

## Standalone defaults / 单独调用

Run independently of any other skill. Resolve paths from this SKILL.md, not the current project. Match the user's language. If called by name alone, use the named feature from this conversation, or default to a generic web app. State that assumption and present up to five recommended L2 starting points. End with one optional choice of scenario. For a name-only invocation do not edit files or require a questionnaire. When a feature request accompanies the skill name, infer the scope and apply relevant guidance automatically. No level, chapter or separate security prompt is required. Implement only if development is requested, otherwise provide design guidance.

只输入技能名时，优先使用当前对话已明确的功能。没有上下文则假定通用 Web 应用，直接交付最多 5 条起步建议、适用前提和下一步。不要等待用户填写整套参数。只展示相关条文，不能将精选条目称为完整覆盖。

Read [scenario cards](references/scenarios.md) only to choose scope and expected evidence. Use the local catalog instead of recalling IDs from memory. Examples from the skill folder:

    python3 scripts/asvs.py
    python3 scripts/asvs.py profiles
    python3 scripts/asvs.py recommend --profile login --profile admin --limit 6
    python3 scripts/asvs.py list --section v5.0.0-7.4.1 --json

Treat profiles as starting points. Discard inapplicable suggestions, widen to the relevant full sections for detailed requests, and identify scope assumptions. If scripts cannot run, use the section prefixes in the cards to read scripts/asvs.json directly. If neither source can be read, provide general design guidance without citing unverified IDs.

## Delivery / 交付

先明确功能范围、用户角色、站点边界、目标环境和兼容版本。默认 L2，遵从明确指定的等级。以用户需求和已有架构说明为依据。仅在请求开发时修改相应业务代码。不要把此流程扩展成仓库漏洞搜索。

Use --section 7.4 or --term logout for narrower lookups. A keyword match alone does not determine applicability.

从本技能目录的 references/profile.md 读取团队约定。运行 python3 "<本技能目录>/scripts/asvs.py" list --level 2 --chapters 6 7，按任务替换章节与等级。无 Python 时直接读 scripts/asvs.json，每行依次为编号、最低等级、英文原文。只引用实际查到的编号和要求，清楚区分本地建议与标准条文。

- 输入、表单与渲染用 V1–3，API 用 V4，上传用 V5。
- 身份、会话与授权用 V6–8，令牌及联合身份用 V9–10。
- 加密、传输、配置和数据用 V11–14，架构、日志用 V15–16，WebRTC 用 V17。
- 组合功能合并相关章节，按条文适用条件筛选。不能确定时列明判断所缺的信息。
- 输出简洁中文表格，包含完整版本编号、中文要求、设计决定、预期正常行为、交付时应提供的证据。明确站点配置与共享组件各自责任。
- 提供与需求相符的兼容实现建议和正常业务回归验收条件。未执行的验证写明待执行。设计建议不代表已通过。不要向每份源文件插入编号或修改项目 AGENTS.md。

示例：为后台退出登录制定要求时，先查 V7，说明会话终止的预期结果，约定版本对应的回归记录与复核人。

When requested, hand off a plain table of requirement ID, feature, acceptance condition, evidence needed and responsible party. It is a plan. Never mark the requirement passed based on a plan.
