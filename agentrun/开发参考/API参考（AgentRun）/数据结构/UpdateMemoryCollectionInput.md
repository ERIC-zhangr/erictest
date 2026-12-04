# UpdateMemoryCollectionInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updatememorycollectioninput
- 更新时间：2026-10-19 11:45:25

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 更新记忆存储入参 |  |
| description | string | 描述 | 更新记忆存储描述 |
| llmConfig | [LLMConfig](LLMConfig.md) | 大语言模型配置信息 |  |
| embedderConfig | [EmbedderConfig](EmbedderConfig.md) | 向量模型配置信息 |  |
| vectorStoreConfig | VectorStoreConfig | 向量数据库配置信息 |  |
| networkConfiguration | [NetworkConfiguration](NetworkConfiguration.md) | 网络配置信息 |  |
| executionRoleArn | string | 执行角色 ARN | acs:ram::188077086902\*\*\*\*:role/fc-test |
| enableConversationHistory | boolean | 是否启用会话历史记录。 |  |
| enableConversationState | boolean | 是否启用会话状态管理。 |  |
| workspaceId | string | 资源所属的工作空间 ID。 | ws-1234567890abcdef |
