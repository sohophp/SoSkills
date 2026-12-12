---
name: asvs-guidance
description: Plan secure web features and select OWASP ASVS 5.0.0 design requirements for implementation. 在设计或实现 Web 功能、登录、权限、表单、文件、数据库、日志和 API 时，依据 OWASP ASVS 5.0.0 给出安全开发要求和验收标准。适用于 PHP、Twig、TypeScript。已有证据的验收交给 asvs-compliance。
---

# 安全开发指导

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

Answer in the language of the request. The evidence CLI generates Chinese status labels and English requirement text. Keep all document references relative to this skill folder. Respect local project conventions.
