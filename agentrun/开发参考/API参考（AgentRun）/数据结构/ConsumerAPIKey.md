# ConsumerAPIKey

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-consumerapikey
- 更新时间：2026-08-22 18:49:55

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 消费者 API 密钥的详细信息，用于 AI 网关的请求鉴权 |  |
| consumerApiKeyId | string | 消费者 API 密钥的唯一标识符 | 12345678-1234-1234-1234-123456789abc |
| maskedKey | string | API 密钥的掩码展示形式，仅显示前后几位字符 | sk-\*\*\*\*1234 |
| modelConnectionId | string | 关联的模型连接标识符 | mc-1234567890abcdef |
| description | string | 消费者 API 密钥的描述信息 | 用于生产环境的API密钥 |
| active | boolean | 密钥是否启用，true 表示启用，false 表示禁用 | true |
| createdAt | string | 消费者 API 密钥的创建时间，采用 ISO 8601 格式 | 2025-01-10T10:30:00Z |
| lastUpdatedAt | string | 消费者 API 密钥最后一次更新的时间，采用 ISO 8601 格式 | 2025-01-10T11:45:00Z |
