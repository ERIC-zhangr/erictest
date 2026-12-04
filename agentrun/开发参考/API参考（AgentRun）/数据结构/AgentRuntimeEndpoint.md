# AgentRuntimeEndpoint

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-agentruntimeendpoint
- 更新时间：2026-09-02 11:40:59

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 智能体运行时端点 |  |
| agentRuntimeId | string | 智能体运行时 ID | ar-1234567890abcdef |
| agentRuntimeEndpointId | string | 智能体运行时端点 ID | are-1234567890abcdef |
| agentRuntimeEndpointArn | string | 智能体运行时端点 ARN | acs:agentrun:cn-hangzhou:1760720386195983:runtime-endpoints/e56d483c-db80-4116-9ec4-25f16f5facfd |
| agentRuntimeEndpointName | string | 智能体运行时端点名称 | production-endpoint |
| description | string | 描述 | Production endpoint for customer service agent |
| status | string | 状态 | ACTIVE |
| statusReason | string | 状态原因 | Endpoint is active and ready |
| targetVersion | string | 目标版本 | LATEST |
| routingConfiguration | [RoutingConfiguration](RoutingConfiguration.md) | 智能体运行时端点的路由配置，支持多版本权重分配 |  |
| endpointPublicUrl | string | 智能体运行时端点的公网访问地址 | https://ar-1234567890abcdef.cn-hangzhou.agentrun.aliyuncs.com |
| disablePublicNetworkAccess | boolean | 是否禁用该端点的公网访问 |  |
| scalingStatus | [ScalingStatus](ScalingStatus.md) | 端点的弹性伸缩状态，包括最小/目标/当前实例数及定时策略（复用 ScalingStatus） |  |
