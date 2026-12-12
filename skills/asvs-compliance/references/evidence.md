# Evidence decisions · 证据判定

Use a distinct project field per site and environment, with a separate stable release identifier. Never include personal data or raw credentials. Use only references the recipient can locate. Copy reviewer and date only from actual review records.

| State | Evidence rule | Next step |
|---|---|---|
| pending 待验收 | Missing, outdated, contradictory, or still awaiting approval | Request the matching release and review record |
| partial 部分满足 | Evidence covers only some required behavior | State what remains unconfirmed |
| failed 未通过 | An existing report explicitly records a failed outcome | Reference the report and request a new result after remediation |
| passed 已通过 | Complete result plus documented human confirmation | Preserve evidence, reviewer, date and decision |
| na 不适用 | Approved scope exclusion with supporting material | Record rationale and recheck when scope changes |

Example for v5.0.0-7.4.1: a design statement alone leaves the result pending. If an existing report covers logout but not expiration, record partial with the relevant report location. A reference to a planned future test is not a result.

示例：已有资料只包含站点 A 的测试环境，站点 B 的生产环境仍为待验收。多个来源相互冲突时，保留各来源定位并请求复核。新版本必须单独建档。报告按未通过、部分满足、待验收排序，顺序不表示风险等级。

Use short citations such as report name, release, page or case number. A SHA-256 snapshot digest can establish byte equality only.
