# ListRateLimitRulesOutput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-listratelimitrulesoutput
- 更新时间：2026-10-15 10:29:20

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 限流规则列表输出 |  |
| pageNumber | integer | 当前页码 | 1 |
| pageSize | integer | 每页记录数 | 20 |
| total | integer | 符合条件的限流规则总数 | 10 |
| items | array | 限流规则列表 |  |
|  | [RateLimitRule](RateLimitRule.md) | 限流规则。 |  |
