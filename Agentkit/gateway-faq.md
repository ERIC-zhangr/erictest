## 如何访问 MCP 服务？

在 MCP 服务详情中可以查看到 MCP 服务集成到典型 IDE 和 CLI 功能的调用示例。详情请参见[获取 MCP 服务调用示例](https://docs.volcengine.com/docs/agentkit/Obtaining_sample_calls_svc)或[获取 MCP 工具集调用示例](https://docs.volcengine.com/docs/agentkit/Obtaining_sample_calls)。

## 如何处理调用 MCP 服务时，返回 403 Forbidden 错误，Response Body 内容为 RBAC: access denied？

请使用携带认证 API KEY 的请求访问 MCP 服务。

## 是否支持 SSE 协议访问 MCP 服务？

暂不支持 SSE 协议。SSE 协议在可靠性和易用性上都存在不足，建议使用 Streamable HTTP。

## 是否支持 STDIO 类型的 MCP 远程访问？

支持，在创建 MCP 服务时选择“部署 MCP 服务 \> STDIO 类型”后会自动提供转换为 remote MCP 的能力。
