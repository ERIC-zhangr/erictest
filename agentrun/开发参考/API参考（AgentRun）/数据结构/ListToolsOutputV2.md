# ListToolsOutputV2

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listtoolsoutputv2
- 更新时间：2026-10-19 11:27:02

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 工具列表查询的返回结果，包含分页信息和工具列表数据。 |  |
| pageSize | integer | 每页返回的工具数量 | 10 |
| pageNumber | integer | 当前页码，从 1 开始 | 1 |
| total | integer | 符合条件的工具总数 | 100 |
| items | array | 当前页的工具列表。 |  |
|  | [Tool](Tool.md) | 工具实体 |  |
