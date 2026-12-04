# UpdateModelInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updatemodelinput
- 更新时间：2026-10-14 18:24:26

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 更新模型的请求参数。 |  |
| name | string | 模型配置名称。 | qwen-model |
| provider | string | 模型提供方。 | DashScope |
| type | string | 模型接入类型。 | OpenAI |
| address | string | 模型服务地址。 | https://dashscope.aliyuncs.com/compatible-mode/v1 |
| apiKey | string | 模型服务 API Key。 | sk-\*\*\*\* |
| models | array | 可用模型列表。 |  |
|  | string | 模型名称。 | qwen-plus |
| desc | string | 模型配置描述。 | 用于调用通义千问模型 |
