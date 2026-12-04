# AiServiceConfig

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-aiserviceconfig
- 更新时间：2026-10-15 10:14:04

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | AI 服务配置。 |  |
| provider | string | 服务提供方。 | DashScope |
| address | string | 服务地址。 | https://dashscope.aliyuncs.com/compatible-mode/v1 |
| enableHealthCheck | boolean | 是否启用健康检查。 |  |
| protocols | array | 协议列表。 |  |
|  | string | 协议。 | HTTPS |
| apiKeys | array | API 密钥列表。 |  |
|  | string | API 密钥。 | api-key-\*\*\*\* |
