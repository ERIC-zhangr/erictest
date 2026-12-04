# ListAgentRuntimeEndpointsInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listagentruntimeendpointsinput
- 更新时间：2026-10-15 10:45:44

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 用于列出智能体运行时端点的请求参数 |  |
| endpointName | string | 按端点名称过滤 | demo-endpoint |
| statuses | array | 按状态过滤 |  |
|  | string | 状态。 | READY |
| pageNumber | integer | 页码 | 1 |
| pageSize | integer | 每页记录数 | 20 |
