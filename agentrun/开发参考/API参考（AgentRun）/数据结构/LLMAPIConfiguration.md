# LLMAPIConfiguration

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-llmapiconfiguration
- 更新时间：2026-10-14 18:35:51

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 大模型 API 配置。 |  |
| removeBasePathOnForward | boolean | 转发请求时是否移除基础路径。 |  |
| basePath | string | API 基础路径。 | /v1 |
| type | string | API 类型。 | LLM |
| modelCategory | string | 模型类别。 | llm |
| aiProtocols | array | AI 协议列表。 |  |
|  | string | AI 协议。 | OpenAI/v1 |
| deployConfigs | array | 模型部署配置列表。 |  |
|  | [LLMDeployConfig](LLMDeployConfig.md) | 模型部署配置。 |  |
| attachPolicyConfigs | array | 附加策略配置列表。 |  |
|  | AttachPolicyConfig | 附加策略配置。 |  |
