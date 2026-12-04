# ErrorResult

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-struct-errorresult
- 更新时间：2026-08-22 18:44:24

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 错误响应结构体 |  |
| code | string | SUCCESS 为成功，失败情况返回对应错误类型，比如 ERR\_BAD\_REQUEST ERR\_VALIDATION\_FAILED ERR\_INTERNAL\_SERVER\_ERROR | SUCCESS |
| requestId | string | 唯一的请求标识符，用于问题追踪 | 55D4BE40-2811-5CFB-8482-E0E98D575B1E |
| message | string | 错误信息描述 | Conflict Transaction, process failed |
