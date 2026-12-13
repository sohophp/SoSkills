# Scenario cards · 推荐范围

These are project presets, not OWASP assurance profiles. Use the leading section first, then select only applicable requirements from the remaining sections. Ask for clarification only when the design changes materially. Each example is an evidence request for future acceptance.

| Profile | Suggested sections | Design choice → evidence to retain |
|---|---|---|
| web · 通用网站 | 2.2 1.2 8.2 14.2 16.5 3.4 15.2 | Identify the owner of each boundary → input contract and approved rendering examples |
| login · 登录 | 6.3 7.2 7.4 3.3 16.3 6.2 7.3 6.1 | Separate password, session and audit responsibilities → sign-in lifecycle results |
| session · 会话 | 7.4 7.3 7.2 7.1 3.3 7.5 14.3 | Agree timeout and termination semantics → session lifecycle record |
| api · 接口 | 4.1 8.2 2.2 15.3 16.5 4.2 12.1 | Define response fields by audience → API contract and access matrix |
| upload · 上传 | 5.2 5.3 5.4 5.1 8.2 2.2 | Specify allowed formats, sizes and ownership → file policy and acceptance results |
| form · 表单 | 2.2 1.2 3.5 2.3 2.4 2.1 | Specify server validation and state changes → form rules and expected outcomes |
| privacy · 隐私 | 14.1 14.2 14.3 16.1 16.2 12.1 | Map sensitive fields to lifecycle decisions → data inventory and retention approvals |
| oauth · 联合登录 | 10.1 10.2 10.3 10.4 10.5 10.6 10.7 9.1 | Distinguish client, relying party and issuer → provider responsibility map |
| admin · 后台 | 8.2 8.3 7.5 6.3 16.3 7.4 13.3 | Assign roles per site → approved operation matrix and audit requirements |
| frontend · 前端 | 3.2 3.4 1.2 3.5 3.3 | Match UI rendering contexts to component contracts → reviewed UI examples |
| logging · 日志 | 16.2 16.3 16.4 16.5 14.2 | Identify required events and excluded data → approved logging policy and redacted samples. L1 covers data protection only. |
| access · 权限 | 8.2 8.3 8.1 16.3 | Assign roles to operations → approved role matrix |

例：多站点共用 PHP 核心时，分别标出核心组件负责人、站点配置负责人和适用版本。不要把一个站点的验收记录套用到其他站点。
