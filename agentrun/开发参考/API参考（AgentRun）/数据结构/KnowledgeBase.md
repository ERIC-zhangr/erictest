# KnowledgeBase

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-knowledgebase
- 更新时间：2026-10-15 10:44:38

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 知识库结构体 |  |
| knowledgeBaseId | string | 知识库 Id | 95cb4f92-7c40-4ba3-9a2a-fea5b7c8190d |
| knowledgeBaseName | string | 知识库名称 | my-knowledgebase-name |
| description | string | 知识库描述 | 我的知识库描述 |
| provider | string | 知识库供应商名称（例如 ragflow，bailian） | bailian |
| credentialName | string | 身份凭证名称 | credentialName |
| createdAt | string | 创建时间 | 2025-12-25T17:27:12.259683+08:00 |
| lastUpdatedAt | string | 最近的更新时间 | 2025-12-25T17:27:12.231272+08:00 |
| providerSettings | object | 知识库供应商配置 |  |
|  | any | 知识库供应商配置详细信息 | { "baseUrl": "https://ragflow.example.com", "apiKey": "your-api-key", "dataset\_ids": ["b2a62730759d11ef987d0242ac120004"] } |
| retrieveSettings | object | 知识库检索配置 |  |
|  | any | 知识库检索配置详细信息 | { "similarity\_threshold": 0.5, "vector\_similarity\_weight": 0.3, "cross\_languages": ["English", "Chinese"] } |
| workspaceId | string | 工作空间 ID | ws-1234567890abcdef |
