# CreateMemoryCollectionInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-creatememorycollectioninput
- 更新时间：2026-10-14 15:17:08

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 记忆存储创建请求参数 |  |
| memoryCollectionName | string | 记忆存储的名称 | my-memory-1 |
| description | string | 描述 | 记忆存储的描述 |
| llmConfig | LLMConfig | 大语言模型配置信息 |  |
| embedderConfig | EmbedderConfig | 向量模型配置信息 |  |
| vectorStoreConfig | VectorStoreConfig | 向量数据库配置信息 |  |
| networkConfiguration | [NetworkConfiguration](NetworkConfiguration.md) | 网络配置信息 |  |
| type | string | 记忆存储类型 | mem0 |
| executionRoleArn | string | 函数执行角色 | acs:ram::188077086902\*\*\*\*:role/fc-test |
| enableConversationHistory | boolean | 是否启用会话历史记录。 |  |
| enableConversationState | boolean | 是否启用会话状态管理。 |  |
| workspaceId | string | 资源所属的工作空间 ID。 | ws-1234567890abcdef |
