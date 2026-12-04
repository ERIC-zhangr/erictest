# ModelConnection

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-modelconnection
- 更新时间：2026-10-15 11:53:21

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 模型连接的详细信息，用于配置 AI 网关与模型提供商之间的连接 |  |
| modelConnectionId | string | 模型连接的唯一标识符 | mc-1234567890abcdef |
| modelConnectionName | string | 模型连接的唯一名称标识 | my-openai-connection |
| description | string | 模型连接的描述信息 | OpenAI GPT-4 connection for production |
| provider | string | 模型提供商名称 | openai |
| providerSettings | [ModelConnectionProviderSettings](ModelConnectionProviderSettings.md) | 模型提供商的配置信息 | {} |
| createdAt | string | 模型连接的创建时间，采用 ISO 8601 格式 | 2025-01-10T10:30:00Z |
| lastUpdatedAt | string | 模型连接最后一次更新的时间，采用 ISO 8601 格式 | 2025-01-10T11:45:00Z |
| workspaceId | string | 模型连接所属的工作空间标识符 | ws-1234567890abcdef |
| modelInfoConfigs | array | 模型元数据配置列表，包含各个模型的功能特性和参数规则 |  |
|  | [ModelInfoConfig](ModelInfoConfig.md) | 模型信息配置。 |  |
| consumerApiKeys | array | 绑定的消费者 API 密钥列表 |  |
|  | [ModelConnectionConsumerAPIKey](ModelConnectionConsumerAPIKey.md) | 消费者 API 密钥。 |  |
