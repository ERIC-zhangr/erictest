# ListTemplatesResult

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-listtemplatesresult
- 更新时间：2026-08-22 18:51:18

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 获取模板列表的统一结果格式 |  |
| code | string | SUCCESS 为成功，失败情况返回对应错误类型，比如 ERR\_BAD\_REQUEST ERR\_VALIDATION\_FAILED ERR\_INTERNAL\_SERVER\_ERROR | SUCCESS |
| requestId | string | 唯一的请求标识符，用于问题追踪 | C0595DB0-D1EE-55C3-8DDD-790872C7EC2F |
| data | [ListTemplatesOutput](ListTemplatesOutput.md) | 模板列表的详细信息 |  |
