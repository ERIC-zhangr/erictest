# BatchEvaluateWorkspacePermissionsOutput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-batchevaluateworkspacepermissionsoutput
- 更新时间：2026-10-15 10:49:06

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 成功响应外层 data 字段；results 顺序与请求 workspaceIds 一致 |  |
| results | array | 各 workspace 的权限校验结果列表；顺序与请求 workspaceIds 一致 |  |
|  | [WorkspacePermissionEvaluateResult](WorkspacePermissionEvaluateResult.md) | 工作空间权限评估结果。 |  |
