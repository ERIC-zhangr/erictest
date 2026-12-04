# UpdateKnowledgeBaseInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-updateknowledgebaseinput
- 更新时间：2026-10-15 10:43:56

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 更新知识库入参信息 |  |
| description | string | 知识库描述 | 知识库描述详情。 |
| credentialName | string | 凭证名称 | test-credential |
| providerSettings | object | 知识库供应商配置 |  |
|  | any | 知识库供应商配置详细信息 | { "baseUrl": "https://ragflow.example.com", "apiKey": "your-api-key", "dataset\_ids": ["b2a62730759d11ef987d0242ac120004"] } |
| retrieveSettings | object | 检索配置 |  |
|  | any | 知识库检索配置详细信息 | { "similarity\_threshold": 0.5, "vector\_similarity\_weight": 0.3, "cross\_languages": ["English", "Chinese"] } |
| workspaceId | string | 工作空间 ID | ws-1234567890abcdef |
