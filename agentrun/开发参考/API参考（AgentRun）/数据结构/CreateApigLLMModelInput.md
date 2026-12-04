# CreateApigLLMModelInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-createapigllmmodelinput
- 更新时间：2026-10-15 10:17:28

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建 API 网关大模型的请求参数。 |  |
| name | string | API 网关大模型配置 名称。 | demo-api |
| provider | string | 服务提供方。 | DashScope |
| type | string | 模型接入类型。 | OpenAI |
| address | string | 服务地址。 | https://dashscope.aliyuncs.com/compatible-mode/v1 |
| apiKey | string | API 密钥。 | api-key-\*\*\*\* |
| desc | string | 配置描述。 | 示例配置 |
| models | array | 模型列表。 |  |
|  | string | 模型名称。 | qwen-plus |
