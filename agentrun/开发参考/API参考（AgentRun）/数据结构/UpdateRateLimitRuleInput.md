# UpdateRateLimitRuleInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updateratelimitruleinput
- 更新时间：2026-10-15 10:42:40

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 更新限流规则的输入参数，仅可更新计数模式、启用状态和时间窗口 |  |
| enabled | boolean | 是否启用该限流规则 | false |
| windows | array | 限流时间窗口配置列表，提供时将整组覆盖 |  |
|  | [WindowLimit](WindowLimit.md) | 限流时间窗口。 |  |
