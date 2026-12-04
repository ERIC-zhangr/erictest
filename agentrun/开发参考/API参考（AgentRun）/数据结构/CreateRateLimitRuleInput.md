# CreateRateLimitRuleInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-createratelimitruleinput
- 更新时间：2026-10-15 10:20:54

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建限流规则所需的输入参数 |  |
| descriptorType | string | 限流规则的描述符类型，如 model、user 等 | key |
| descriptorId | string | 限流规则的描述符标识；非 model 维时必填，model 维由服务端拼接 | model:gpt-4 |
| enabled | boolean | 是否启用该限流规则 | true |
| windows | array | 限流时间窗口配置列表，至少需要一个窗口 |  |
|  | [WindowLimit](WindowLimit.md) | 限流时间窗口。 |  |
