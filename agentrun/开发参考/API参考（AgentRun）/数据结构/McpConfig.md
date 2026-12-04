# McpConfig

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-mcpconfig
- 更新时间：2026-10-19 11:40:03

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | MCP 工具配置。 |  |
| sessionAffinity | string | 会话亲和性策略，用于控制请求的路由方式。NONE：无亲和性，MCP\_SSE：基于 SSE 的会话亲和性，MCP\_STREAMABLE：基于流式 HTTP 的会话亲和性 | MCP\_STREAMABLE |
| sessionAffinityConfig | string | 会话亲和配置，JSON 字符串。 | { "sessionAffinity": "HeaderFiled" } |
| proxyEnabled | boolean | 是否启用 MCP 代理。 | true |
| mcpProxyConfiguration | McpProxyConfiguration | MCP 代理配置。 |  |
| boundConfiguration | [BoundConfiguration](BoundConfiguration.md) | 工具与 HTTP 路径、方法的绑定配置。 |  |
