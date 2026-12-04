# CreateFunagentInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-createfunagentinput
- 更新时间：2026-10-15 10:26:29

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 与 funagent-core `CreateFunAgentRequest` 一致，但 **不含** `version`（由 POP 后端/适配层填默认值或 core 侧策略决定）。除 `regionId` 外均为非指针值类型，`@required` 同 core 必填语义。`regionId` 可选（`omitempty`）。`vswitchIds` 为 JSON 数组字符串，必填。不含服务端字段：`funAgentId`、`status`、`tenantId`、`endpoint`、`imageUrl`。 |  |
| funAgentName | string | `string`，必填 | demo-funagent |
| description | string | `string`，必填 | 示例描述 |
| regionId | string | 可选； `omitempty` | cn-hangzhou |
| vpcId | string | `string`，必填 | vpc-1234567890abcdef |
| vswitchIds | string | `string`，必填；JSON 数组 [{vswitchId, zoneId}]（core 解码为 `*string` 但校验非空） | vsw-1234567890abcdef |
| securityGroupId | string | `string`，必填 | sg-1234567890abcdef |
| cpu | number | `float64`，必填 | 2 |
| memory | integer | `int32`，必填 | 4096 |
| replicas | integer | `int32`，必填 | 1 |
| adminName | string | `string`，必填 | admin |
| adminSecret | string | `string`，必填 | admin-secret-\*\*\*\* |
| dbType | string | `string`，必填 | PostgreSQL |
| dbName | string | `string`，必填 | agentrun |
| dbInstanceId | string | `string`，必填 | pgm-1234567890abcdef |
| dbHost | string | `string`，必填 | example.rds.aliyuncs.com |
| dbPort | integer | `int32`，必填 | 5432 |
| dbUsername | string | `string`，必填 | agentrun |
| dbPassword | string | `string`，必填 | db-password-\*\*\*\* |
| dbConnections | integer | `int32`，必填 | 100 |
