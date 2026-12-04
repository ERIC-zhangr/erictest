# AgentRuntime

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-agentruntime
- 更新时间：2026-11-11 23:33:57

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 智能体运行时信息。 |  |
| agentRuntimeId | string | 智能体运行时的唯一标识符 | ar-1234567890abcdef |
| agentRuntimeName | string | 智能体运行时名称。 | my-agent-runtime |
| agentRuntimeArn | string | 智能体运行时的全局唯一资源名称 | acs:agentrun:cn-hangzhou:1760720386195983:runtimes/7a1b6d39-9f8f-4ce2-b9c9-6db1b0b9e169 |
| createdAt | string | 智能体运行时的创建时间，采用 ISO 8601 格式 | 2025-01-10T10:30:00Z |
| status | string | 智能体运行时的当前状态，如 READY（就绪）、CREATING（创建中）、FAILED（失败）等 | READY |
| statusReason | string | 当前状态的原因说明（如适用） | Runtime is ready for use |
| lastUpdatedAt | string | 智能体运行时最后一次更新的时间，采用 ISO 8601 格式 | 2025-01-10T11:45:00Z |
| description | string | 智能体运行时描述。 | AI agent runtime for customer service automation |
| executionRoleArn | string | 为智能体运行时提供访问云服务权限的执行角色 ARN | acs:ram::1760720386195983:role/AgentRunExecutionRole |
| credentialName | string | 访问智能体运行时使用的凭证名称。 | my-credential |
| externalAgentEndpointUrl | string | 外部智能体的访问端点地址。 | https://external-agent.example.com/api |
| agentRuntimeVersion | string | 智能体运行时版本号。 | 1 |
| artifactType | string | 智能体运行时的部署类型，支持 Code（代码模式）和 Container（容器模式） | Code |
| codeConfiguration | [CodeConfiguration](CodeConfiguration.md) | 当 artifactType 为 Code 时的代码配置信息 | {} |
| containerConfiguration | [ContainerConfiguration](ContainerConfiguration.md) | 当 artifactType 为 Container 时的容器配置信息 | {} |
| networkConfiguration | [NetworkConfiguration](NetworkConfiguration.md) | 智能体运行时的网络配置信息 | {} |
| protocolConfiguration | [ProtocolConfiguration](ProtocolConfiguration.md) | 智能体运行时的通信协议配置 | {} |
| cpu | number | 智能体运行时分配的 CPU 资源，单位为核数 | 2.0 |
| memory | integer | 智能体运行时分配的内存资源，单位为 MB | 2048 |
| diskSize | integer | 磁盘大小 | 10240 |
| port | integer | 智能体运行时监听的端口号 | 8080 |
| sessionConcurrencyLimitPerInstance | integer | 每个运行时实例允许的最大并发会话数 | 100 |
| logConfiguration | [LogConfiguration](LogConfiguration.md) | SLS（简单日志服务）配置 | {} |
| healthCheckConfiguration | [HealthCheckConfiguration](HealthCheckConfiguration.md) | 智能体运行时健康检查配置。 | {} |
| sessionIdleTimeoutSeconds | integer | 会话的空闲超时时间，单位为秒。实例没有会话请求后处于空闲状态，空闲态为闲置计费模式，超过此超时时间后会话自动过期，不可继续使用 | 3600 |
| enableSessionIsolation | boolean | 是否启用会话隔离，启用后每个会话将在独立的环境中运行 | false |
| disableOndemand | boolean | 是否禁用按需弹性能力。默认为 false，设置为 true 时关闭按需弹性 | false |
| disableSessionAffinity | boolean | 是否禁用会话亲和性。默认为 false（即默认启用会话亲和），设置为 true 时关闭会话亲和 | false |
| sessionAffinityType | string | 会话亲和模式。NONE 表示关闭会话亲和；HEADER\_FIELD 表示基于请求头的会话亲和；GENERATED\_COOKIE 表示由 FC 生成 Cookie 进行会话亲和；COOKIE 为兼容别名，服务端会归一为 GENERATED\_COOKIE | GENERATED\_COOKIE |
| headerFieldName | string | 当 sessionAffinityType 为 HEADER\_FIELD 时用于会话亲和的请求头名称 | x-agentrun-session-id |
| resourceGroupId | string | 资源所属的资源组 ID。 | rg-acfm2pz25js\*\*\*\* |
| workspaceId | string | 所属工作空间 ID。 | ws-1234567890abcdef |
| nasConfig | [NASConfig](NASConfig.md) | NAS 挂载配置。 | {} |
| ossMountConfig | [OSSMountConfig](OSSMountConfig.md) | OSS 挂载配置。 | {} |
| environmentVariables | object | 智能体运行时的环境变量配置 | {"ENV\_VAR1":"value1","ENV\_VAR2":"value2"} |
|  | string | 智能体运行时的环境变量配置 | ENV\_VAR1=value1,ENV\_VAR2=value2 |
| systemTags | array | 智能体运行时系统标签。 | system-tag-1,system-tag-2 |
|  | string | 智能体运行时系统标签。 | system-tag-1,system-tag-2 |
| agentIdentityEnabled | string | 是否启用智能体身份能力。 | true |
| agentIdentityConfig | [RuntimeAgentIdentityConfig](RuntimeAgentIdentityConfig.md) | 智能体身份配置。 |  |
| edition | string | 运行时版本规格。 | standard |
