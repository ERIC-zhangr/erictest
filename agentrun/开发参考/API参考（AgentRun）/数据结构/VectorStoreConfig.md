# VectorStoreConfig

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-vectorstoreconfig
- 更新时间：2026-10-19 11:45:52

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 向量数据库配置信息 |  |
| provider | string | 向量数据库提供商 | aliyun\_tablestore |
| config | object | 配置 |  |
| endpoint | string | OTS 访问地址。 | https://xx.cn-hangzhou.vpc.tablestore.aliyuncs.com |
| instanceName | string | 实例名称 | ots1 |
| vectorDimension | integer | 向量维度 | 1536 |
| collectionName | string | 记忆库表名 | mem0 |
| mysqlConfig | object | MySQL 向量存储配置。 |  |
| host | string | 数据库主机地址。 | mysql.example.com |
| dbName | string | 数据库名 | agentrun |
| collectionName | string | 集合名称。 | memory\_collection |
| user | string | 数据库用户名。 | agentrun\_user |
| credentialName | string | 向量存储配置关联的凭证名称。 | model-service-credential |
| vectorDimension | integer | 向量维度。 | 1536 |
| port | integer | 端口 | 8080 |
