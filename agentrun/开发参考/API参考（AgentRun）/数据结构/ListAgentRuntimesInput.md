# ListAgentRuntimesInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-listagentruntimesinput
- 更新时间：2026-10-15 10:37:35

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 用于列出智能体运行时的请求参数 |  |
| agentRuntimeName | string | 按名称过滤 | my-agent-runtime |
| statuses | array | 按状态过滤 | READY,CREATING |
|  | string | 状态。 | READY |
| systemTags | array | 按系统标签过滤 | acs:ecs:tag1,acs:ecs:tag2 |
|  | string | 系统标签。 | managed |
| pageNumber | integer | 页码 | 1 |
| pageSize | integer | 每页记录数 | 20 |
