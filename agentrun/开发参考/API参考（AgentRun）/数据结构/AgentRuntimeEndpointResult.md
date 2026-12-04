# AgentRuntimeEndpointResult

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-agentruntimeendpointresult
- 更新时间：2026-08-22 18:32:56

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建、获取智能体运行时端点的统一结果格式 |  |
| code | string | SUCCESS 为成功，失败情况返回对应错误类型，比如 ERR\_BAD\_REQUEST ERR\_VALIDATION\_FAILED ERR\_INTERNAL\_SERVER\_ERROR | SUCCESS |
| requestId | string | 唯一的请求标识符，用于问题追踪 | 019FC809-xxxx-xxxx-xxxx-84F56F21F83B" |
| data | [AgentRuntimeEndpoint](AgentRuntimeEndpoint.md) | 智能体运行时端点的详细信息 |  |
