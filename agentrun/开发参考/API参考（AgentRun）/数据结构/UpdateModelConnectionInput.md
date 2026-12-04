# UpdateModelConnectionInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updatemodelconnectioninput
- 更新时间：2026-10-15 11:21:43

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 更新模型连接的输入参数，所有字段均为可选，仅更新提供的字段 |  |
| description | string | 更新后的描述信息 | Updated connection description |
| providerSettings | [ModelConnectionProviderSettings](ModelConnectionProviderSettings.md) | 更新后的模型提供商配置信息 | {} |
| modelInfoConfigs | array | 更新后的模型元数据配置列表 |  |
|  | [ModelInfoConfig](ModelInfoConfig.md) | 模型信息配置。 |  |
| consumerApiKeys | array | 更新绑定的消费者 API 密钥列表 |  |
|  | object |  |  |
| apiKeyId | string | API 密钥 ID。 | key-1234567890abcdef |
| value | string | API 密钥值。 | api-key-\*\*\*\* |
