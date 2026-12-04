# GetFunagentVersionsResult

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-getfunagentversionsresult
- 更新时间：2026-08-22 19:01:43

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 与 ListFunagentsResult 一致的信封：code、requestId、data |  |
| code | string | SUCCESS 为成功，失败情况返回对应错误类型，比如 ERR\_BAD\_REQUEST ERR\_VALIDATION\_FAILED ERR\_INTERNAL\_SERVER\_ERROR | SUCCESS |
| requestId | string | 唯一的请求标识符，用于问题追踪 | F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E |
| data | GetFunagentVersionsOutput | 版本列表数据 |  |
