# BatchEvaluateWorkspacePermissionsResult

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-batchevaluateworkspacepermissionsresult
- 更新时间：2026-10-15 10:34:04

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 成功：code=OK，data 为 BatchEvaluateWorkspacePermissionsOutput；失败见统一错误 JSON（与 respond.go 一致） |  |
| code | string | OK 表示成功 | SUCCESS |
| requestId | string | 与响应头 x-funagent-request-id 对应 | F8A0F5F3-0C3E-4C82-9D4F-5E4B6A7C8D9E |
| data | BatchEvaluateWorkspacePermissionsOutput | 工作空间权限评估结果。 |  |
