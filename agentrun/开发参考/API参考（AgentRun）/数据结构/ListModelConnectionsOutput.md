# ListModelConnectionsOutput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listmodelconnectionsoutput
- 更新时间：2026-10-15 10:14:18

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 模型连接列表输出 |  |
| pageNumber | integer | 当前页码 | 1 |
| pageSize | integer | 每页记录数 | 20 |
| total | integer | 符合条件的模型连接总数 | 10 |
| items | array | 模型连接列表 |  |
|  | [ModelConnection](ModelConnection.md) | 模型连接。 |  |
