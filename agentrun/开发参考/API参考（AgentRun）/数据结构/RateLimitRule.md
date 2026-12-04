# RateLimitRule

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-ratelimitrule
- 更新时间：2026-10-15 10:08:43

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 限流规则的详细信息，用于控制 AI 网关的请求速率 |  |
| rateLimitRuleId | string | 限流规则的唯一标识符 | 12345678-1234-1234-1234-123456789abc |
| descriptorType | string | 限流规则的描述符类型，如 model、user 等 | model |
| descriptorId | string | 限流规则的描述符标识，用于关联具体的限流对象 | model:gpt-4 |
| enabled | boolean | 限流规则是否启用，true 表示启用，false 表示禁用 | true |
| createdAt | string | 限流规则的创建时间，采用 ISO 8601 格式 | 2025-01-10T10:30:00Z |
| lastUpdatedAt | string | 限流规则最后一次更新的时间，采用 ISO 8601 格式 | 2025-01-10T11:45:00Z |
| windows | array | 限流时间窗口配置列表，支持多个窗口叠加限流 |  |
|  | [WindowLimit](WindowLimit.md) | 限流时间窗口。 |  |
