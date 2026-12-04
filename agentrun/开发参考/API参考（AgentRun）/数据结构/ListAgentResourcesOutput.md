# ListAgentResourcesOutput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listagentresourcesoutput
- 更新时间：2026-10-15 10:24:36

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 获取智能体资源列表的输出数据结构 |  |
| pageNumber | integer | 当前页码，从 1 开始计数 | 1 |
| pageSize | integer | 每页返回的记录数量 | 20 |
| total | integer | 符合条件的资源总数 | 100 |
| items | array | 智能体资源的列表 |  |
|  | [AgentResource](AgentResource.md) | 智能体资源。 |  |
