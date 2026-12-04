# ScalingStatus

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-scalingstatus
- 更新时间：2026-08-22 19:13:41

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 预留实例弹性配置 |  |
| minInstances | integer | 最小实例数量 | 1 |
| targetInstances | integer | 目标实例数量 | 2 |
| currentInstances | integer | 当前实例数 | 2 |
| currentError | string | 当前错误 | error |
| scheduledPolicies | array | 定时伸缩策略 |  |
|  | [ScheduledPolicy](ScheduledPolicy.md) | 预留配置策略 |  |
