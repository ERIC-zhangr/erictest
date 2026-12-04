# UpdateFunagentInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updatefunagentinput
- 更新时间：2026-10-15 10:21:44

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | PATCH 语义的可选字段；未传字段不修改。JSON omitempty。 |  |
| description | string | 描述 | 示例描述 |
| version | string | 包版本 | 1.0.0 |
| cpu | number | CPU 核数 | 2 |
| memory | integer | 内存 MB | 4096 |
| replicas | integer | 副本数 | 1 |
| adminName | string | 管理员用户名 | admin |
| adminSecret | string | 敏感字段 | admin-secret-\*\*\*\* |
| dbType | string | 数据库类型 | PostgreSQL |
| dbName | string | 数据库名 | agentrun |
| dbInstanceId | string | 数据库实例 ID | pgm-1234567890abcdef |
| dbHost | string | 数据库主机 | example.rds.aliyuncs.com |
| dbPort | integer | 数据库端口 | 5432 |
| dbUsername | string | 数据库用户名 | agentrun |
| dbPassword | string | 敏感字段 | db-password-\*\*\*\* |
| dbConnections | integer | 数据库连接数 | 100 |
