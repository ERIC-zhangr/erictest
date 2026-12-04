# ListFunagentsInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listfunagentsinput
- 更新时间：2026-10-15 10:14:58

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | POP 使用 pageNumber/pageSize；转发 funagent-core 时映射为 limit=pageSize、offset=(pageNumber-1)\*pageSize |  |
| funagentName | string | 按名称过滤 | demo-funagent |
| status | string | 按状态过滤 | READY |
| pageNumber | integer | 页码 | 1 |
| pageSize | integer | 页面大小 | 20 |
