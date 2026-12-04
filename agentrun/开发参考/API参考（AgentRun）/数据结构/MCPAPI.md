# MCPAPI

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-mcpapi
- 更新时间：2026-10-14 18:25:51

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | MCP API 配置。 |  |
| description | string | MCP API 描述。 | 文档处理 MCP API |
| toolId | string | 关联的工具 ID。 | tool-abc123 |
| match | MCPMatch | 请求匹配配置。 |  |
| backendConfig | MCPBackendConfig | 后端服务配置。 |  |
| protocol | string | 通信协议。 | HTTP |
| exposedUriPath | string | 对外暴露的 URI 路径。 | /mcp |
| mcpStatisticsEnable | boolean | 是否启用 MCP 调用统计。 |  |
| toolsConfig | string | MCP 工具配置，JSON 字符串。 | {"tools":[]} |
