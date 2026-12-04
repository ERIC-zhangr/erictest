# CreateKnowledgeBaseInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-createknowledgebaseinput
- 更新时间：2026-10-15 10:47:38

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 创建知识库输入 |  |
| knowledgeBaseName | string | 知识库名称 | my-knowledgebase-name |
| description | string | 知识库描述 | 我的知识库描述 |
| provider | string | 知识库供应商 | bailian |
| credentialName | string | 凭证名称 | credentialName |
| providerSettings | object | 知识库供应商配置 |  |
|  | any | 知识库供应商配置详情 | { "baseUrl": "https://ragflow.example.com", "apiKey": "your-api-key", "dataset\_ids": ["b2a62730759d11ef987d0242ac120004"] } |
| retrieveSettings | object | 检索配置 |  |
|  | any | 知识库检索配置详情 | { "similarity\_threshold": 0.5, "vector\_similarity\_weight": 0.3, "cross\_languages": ["English", "Chinese"] } |
| workspaceId | string | 工作空间 ID | ws-1234567890abcdef |
