# CreateConsumerAPIKeyOutput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-createconsumerapikeyoutput
- 更新时间：2026-08-22 18:55:02

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建消费者 API 密钥的输出，包含完整密钥（仅创建时返回一次） |  |
| consumerApiKeyId | string | 消费者 API 密钥的唯一标识符 | 12345678-1234-1234-1234-123456789abc |
| maskedKey | string | API 密钥的掩码展示形式 | sk-\*\*\*\*1234 |
| modelConnectionId | string | 关联的模型连接标识符 | mc-1234567890abcdef |
| description | string | 消费者 API 密钥的描述信息 | 用于生产环境的API密钥 |
| active | boolean | 密钥是否启用 | true |
| apiKey | string | 完整的 API 密钥明文，仅在创建时返回一次，请妥善保存 | sk-xxxxxxxxxxxxxxxxxxxx |
| createdAt | string | 创建时间，采用 ISO 8601 格式 | 2025-01-10T10:30:00Z |
| lastUpdatedAt | string | 更新时间，采用 ISO 8601 格式 | 2025-01-10T10:30:00Z |
