# ListRateLimitRulesResult

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listratelimitrulesresult
- 更新时间：2026-08-22 19:05:07

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 获取限流规则列表的统一结果格式 |  |
| code | string | SUCCESS 为成功，失败情况返回对应错误类型 | SUCCESS |
| requestId | string | 唯一的请求标识符，用于问题追踪 | F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E |
| data | [ListRateLimitRulesOutput](ListRateLimitRulesOutput.md) | 限流规则列表的详细信息 | {} |
