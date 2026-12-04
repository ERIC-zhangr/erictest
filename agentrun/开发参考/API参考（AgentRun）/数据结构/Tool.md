# Tool

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-tool
- 更新时间：2026-10-14 14:59:18

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 工具信息。 |  |
| toolId | string | 工具的唯一标识符，由系统自动生成 | tool-abc123 |
| toolName | string | 工具名称。 | my-mcp-tool |
| workspaceId | string | 工具所属的工作空间标识符 | workspace-xyz789 |
| description | string | 工具描述。 | 这是一个用于处理文档的 MCP 工具 |
| toolType | string | 工具的类型，支持：MCP（Model Context Protocol 工具）、FUNCTIONCALL（函数调用工具）、SKILL（技能工具） | MCP |
| createMethod | string | 工具的创建方式，支持：MCP\_REMOTE（远程 MCP 服务器）、MCP\_LOCAL\_STDIO（本地 MCP 标准输入输出）、MCP\_BUNDLE（MCP 打包部署）、CODE\_PACKAGE（代码包部署）、OPENAPI\_IMPORT（OpenAPI 导入） | MCP\_REMOTE |
| protocolSpec | string | 工具协议规范，JSON 字符串。 | {"openapi":"3.0.0"} |
| mcpConfig | McpConfig | MCP 工具的配置信息，包括会话亲和性、代理配置等 |  |
| status | string | 工具的当前运行状态，如：Running（运行中）、Stopped（已停止）、Failed（失败）等 | Running |
| statusReason | string | 工具状态原因；失败或异常时包含错误信息。 | test reason |
| executionRoleArn | string | 工具执行角色 ARN。 | acs:ram::123456789:role/AliyunFCDefaultRole |
| artifactType | string | 工具部署的制品类型，支持：Code（代码包）、Container（容器镜像） | Code |
| networkConfiguration | [NetworkConfiguration](NetworkConfiguration.md) | 工具网络配置。 |  |
| codeConfiguration | [CodeConfiguration](CodeConfiguration.md) | 代码包类型工具的配置信息，包括代码位置、入口函数等 |  |
| containerConfiguration | [ContainerConfiguration](ContainerConfiguration.md) | 容器类型工具的配置信息，包括镜像地址、启动命令等 |  |
| logConfiguration | [LogConfiguration](LogConfiguration.md) | 工具日志配置。 |  |
| ossMountConfig | [OSSMountConfig](OSSMountConfig.md) | 工具 OSS 挂载配置。 |  |
| nasConfig | [NASConfig](NASConfig.md) | 工具 NAS 挂载配置。 |  |
| cpu | number | 工具实例的 CPU 核心数，单位为核 | 0.5 |
| memory | integer | 工具实例的内存大小，单位为 MB | 512 |
| port | integer | 工具服务监听的端口号 | 8080 |
| createdAt | string | 工具的创建时间，ISO 8601 格式 | 2025-09-10T10:00:00Z |
| updatedAt | string | 工具的最后更新时间，ISO 8601 格式 | 2025-09-10T12:00:00Z |
| credentialName | string | 访问外部服务使用的凭证名称。 | my-credential |
| timeout | integer | 工具执行的超时时间，单位为秒 | 300 |
| environmentVariables | object | 工具运行时的环境变量配置，键值对形式 | {"ENV": "production", "LOG\_LEVEL": "info"} |
|  | string | 环境变量 | {'PYTHON\_ENVIRONMENT': 'prod'} |
| agentIdentityEnabled | boolean | 是否启用智能体身份能力。 |  |
| agentIdentityConfig | [ToolAgentIdentityConfig](ToolAgentIdentityConfig.md) | 智能体身份配置。 |  |
