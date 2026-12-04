# Funagent

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-funagent
- 更新时间：2026-10-15 14:56:01

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | FunAgent 实例信息。 |  |
| funagentId | string | UUID 字符串 | funagent-1234567890abcdef |
| funagentName | string | Funagent 名称 | demo-funagent |
| regionId | string | 地域 ID | cn-hangzhou |
| vpcId | string | 专有网络 VPC ID。 | vpc-1234567890abcdef |
| vswitchIds | string | 与存储一致时为 JSON 字符串 | vsw-1234567890abcdef |
| securityGroupId | string | 安全组 ID | sg-1234567890abcdef |
| cpu | number | CPU 核数 | 2 |
| memory | integer | 内存 MB | 4096 |
| replicas | integer | 副本数 | 1 |
| adminName | string | 管理员用户名 | admin |
| adminSecret | string | 敏感；响应中应脱敏 | admin-secret-\*\*\*\* |
| dbType | string | 数据库类型 | PostgreSQL |
| dbName | string | 数据库名 | agentrun |
| dbInstanceId | string | 数据库实例 ID | pgm-1234567890abcdef |
| dbHost | string | 数据库主机 | example.rds.aliyuncs.com |
| dbPort | integer | 数据库端口 | 5432 |
| dbUsername | string | 数据库用户名 | agentrun |
| dbPassword | string | 敏感；响应中应脱敏 | db-password-\*\*\*\* |
| dbConnections | integer | 数据库连接数 | 100 |
| endpoint | string | 访问端点 | https://example.com |
| version | string | 包版本 | 1.0.0 |
| status | string | 状态 | READY |
| description | string | 描述 | 示例描述 |
| tenantId | string | 租户 ID | 1234567890123456 |
| createdAt | string | 创建时间。 | 2025-01-10T10:30:00Z |
| updatedAt | string | 更新时间。 | 2025-01-10T11:45:00Z |
| imageUrl | string | 镜像 URL | registry.cn-hangzhou.aliyuncs.com/example/agentrun:latest |
