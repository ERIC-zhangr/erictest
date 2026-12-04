# Sandbox

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-sandbox
- 更新时间：2026-03-23 17:36:24

| 名称 | 类型 | 描述 | 示例值 |
| --- | --- | --- | --- |
|  | object | AgentRun 沙箱实例 |  |
| sandboxId | string | 沙箱 ID | 01KAWBP6JQD0J3Z34BP4WMX1KG |
| templateId | string | 模板 ID | 8d409d30-cac1-445a-95d5-476c47780336.schema |
| templateName | string | 模板名称 | my-template |
| status | string | 状态 | READY |
| createdAt | string | 沙箱创建时间 | 2025-11-26T10:54:17.770719+08:00 |
| lastUpdatedAt | string | 最后更新时间 | 2025-11-26T10:54:17.770719+08:00 |
| sandboxIdleTimeoutSeconds | integer | 沙箱空闲超时时间（秒） | 1800 |
| endedAt | string | 沙箱终止时间 | 2025-11-26T10:54:17.770719+08:00 |
| sandboxArn | string | 沙箱资源 ARN | acs:ram::1760720386195983:role/aliyunfcdefaultrole |
| sandboxIdleTTLInSeconds | integer | 沙箱生命周期时间（已弃用） | 已弃用 |
| metadata | object | 沙箱元数据 | {} |
