# DiscoveryEndpoint

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-discoveryendpoint
- 更新时间：2026-10-16 10:39:34

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 发现端点。 |  |
| name | string | 发现端点的名称。 | demo-discovery-endpoint |
| agentEndpointConfigs | array | 智能体端点配置列表。 |  |
|  | [AgentEndpointConfig](AgentEndpointConfig.md) | 智能体端点配置中的单个条目。 |  |
| credentialName | string | 该发现端点使用的凭证名称 | model-service-credential |
| returnAgentCredentialContent | boolean | 是否在发现结果中返回 agent 的凭证内容 |  |
