# IMBotMetadata

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-imbotmetadata
- 更新时间：2026-10-16 11:09:36

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | IM Bot 配置。 |  |
| agentRuntimeId | string | 关联的智能体运行时 ID。 | ar-1234567890abcdef |
| agentRuntimeEndpointId | string | 关联的智能体运行时端点 ID。 | are-1234567890abcdef |
| agentRuntimeEndpointUrl | string | 智能体运行时端点地址。 | https://example.com/invoke |
| protocolType | string | 协议类型。 | HTTP |
| role | string | FC 执行角色 ARN。 | user |
| customFunctionMeta | string | 自定义函数配置。 | {"functionName":"demo-function"} |
