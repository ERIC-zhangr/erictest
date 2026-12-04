# CreateModelConnectionInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-createmodelconnectioninput
- 更新时间：2026-10-15 10:16:56

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建模型连接所需的输入参数 |  |
| modelConnectionName | string | 模型连接的唯一名称标识 | my-openai-connection |
| description | string | 模型连接的描述信息 | OpenAI GPT-4 connection for production |
| provider | string | 模型提供商名称 | openai |
| providerSettings | [ModelConnectionProviderSettings](ModelConnectionProviderSettings.md) | 模型提供商的配置信息，包括基础 URL、模型列表等 | {} |
| workspaceId | string | 模型连接所属的工作空间标识符 | ws-1234567890abcdef |
| modelInfoConfigs | array | 模型元数据配置列表 |  |
|  | [ModelInfoConfig](ModelInfoConfig.md) | 模型信息配置。 |  |
| consumerApiKeys | array | 要绑定的消费者 API 密钥列表；空表示开放模式 |  |
|  | object |  |  |
| apiKeyId | string | API 密钥 ID。 | key-1234567890abcdef |
| value | string | API 密钥值。 | api-key-\*\*\*\* |
