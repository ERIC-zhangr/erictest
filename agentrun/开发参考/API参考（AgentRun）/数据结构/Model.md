# Model

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-model
- 更新时间：2026-10-14 18:28:51

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 模型信息。 |  |
| modelId | string | 模型 ID。 | model-abc123 |
| tenantId | string | 租户 ID。 | 1234567890123456 |
| name | string | 模型配置名称。 | qwen-model |
| provider | string | 模型提供方。 | DashScope |
| type | string | 模型接入类型。 | OpenAI |
| address | string | 模型服务地址。 | https://dashscope.aliyuncs.com/compatible-mode/v1 |
| apiKey | string | 模型服务 API Key。 | sk-\*\*\*\* |
| models | string | 可用模型列表。 | ["qwen-plus"] |
| modelsWeight | string | 模型权重配置。 | qwen-plus:100 |
| desc | string | 模型配置描述。 | 用于调用通义千问模型 |
| createdTime | string | 创建时间。 | 2025-09-10T10:00:00Z |
| updateTime | string | 更新时间。 | 2025-09-10T12:00:00Z |
| gatewayId | string | 关联的网关 ID。 | gw-abc123 |
| targetId | string | 关联的后端服务 ID。 | target-abc123 |
