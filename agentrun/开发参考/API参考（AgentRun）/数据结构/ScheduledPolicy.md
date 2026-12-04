# ScheduledPolicy

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-scheduledpolicy
- 更新时间：2026-08-22 19:14:02

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 预留配置策略 |  |
| name | string | 策略名称 | scale-up-morning |
| startTime | string | 策略生效时间 | 2024-01-01T08:00:00 |
| endTime | string | 策略失效时间 | 2024-01-01T08:00:00 |
| scheduleExpression | string | 定时配置 | cron(0 8 \* \* ? \*) |
| timeZone | string | 时区 | Asia/Shanghai |
| target | integer | 策略目标实例数 | 20 |
