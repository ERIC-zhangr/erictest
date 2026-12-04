# ListWorkspacesOutput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listworkspacesoutput
- 更新时间：2026-10-19 11:38:34

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 分页返回的工作空间列表数据 |  |
| workspaces | array | 当前页的工作空间详情数组 |  |
|  | [Workspace](Workspace.md) | 工作空间中的单个条目。 |  |
| total | integer | 符合条件的工作空间总数量 | 100 |
| pageNumber | integer | 当前页码，从 1 开始 | 1 |
| pageSize | integer | 本页返回的工作空间数量 | 10 |
