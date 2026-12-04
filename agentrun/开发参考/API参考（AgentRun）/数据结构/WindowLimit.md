# WindowLimit

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-windowlimit
- 更新时间：2026-08-22 19:17:54

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 限流规则中的时间窗口配置，定义在指定时间段内允许的最大请求数 |  |
| durationSecs | integer | 限流时间窗口的持续时间，单位为秒 | 60 |
| limit | integer | 在指定时间窗口内允许的最大请求数量 | 100 |
