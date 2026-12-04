# CreateAgentRuntimeEndpointInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-createagentruntimeendpointinput
- 更新时间：2026-09-02 11:48:18

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建智能体运行时端点输入 |  |
| targetVersion | string | 智能体运行时的目标版本 | LATEST |
| agentRuntimeEndpointName | string | 智能体运行时端点名称 | production-endpoint |
| description | string | 描述 | Production endpoint for customer service agent |
| routingConfiguration | [RoutingConfiguration](RoutingConfiguration.md) | 智能体运行时端点的路由配置，支持多版本权重分配 | {} |
| disablePublicNetworkAccess | boolean | 是否禁用该端点的公网访问 |  |
| scalingConfig | [ScalingConfig](ScalingConfig.md) | 端点的弹性伸缩配置，包括最小实例数和定时扩容策略（复用 ScalingConfig） |  |
