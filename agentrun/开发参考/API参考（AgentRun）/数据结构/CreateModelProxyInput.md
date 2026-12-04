# CreateModelProxyInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-createmodelproxyinput
- 更新时间：2026-10-14 15:12:13

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建模型代理时使用的输入参数。 |  |
| modelProxyName | string | 模型代理名称。 | modelProxyName |
| description | string | 描述 | 1 |
| modelType | string | 模型类型   - system 系统内置模型 - deployment 自定义部署模型 | system |
| proxyMode | string | 模型代理的代理模式。 | proxyMode |
| proxyConfig | [ProxyConfig](ProxyConfig.md) | 模型代理的代理配置。 |  |
| credentialName | string | 模型代理关联的凭证名称。 | credentialName |
| serviceRegionId | string | 模型代理服务所在的地域 ID。 | serviceRegionId |
| litellmVersion | string | 模型代理使用的 LiteLLM 版本。 | litellmVersion |
| cpu | number | cpu 核数 | 1 |
| memory | integer | memory 大小 | 31 |
| networkConfiguration | [NetworkConfiguration](NetworkConfiguration.md) | 网络模式 |  |
| logConfiguration | [LogConfiguration](LogConfiguration.md) | 智能体运行时的 SLS（简单日志服务）配置 |  |
| armsConfiguration | [ArmsConfiguration](ArmsConfiguration.md) | 是否启用应用实时监控服务（ARMS） |  |
| executionRoleArn | string | 执行角色 ARN | executionRoleArn |
| workspaceId | string | 资源所属的工作空间 ID。 | ws-1234567890abcdef |
