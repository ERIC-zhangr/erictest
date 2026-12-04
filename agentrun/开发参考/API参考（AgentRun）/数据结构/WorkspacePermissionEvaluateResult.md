# WorkspacePermissionEvaluateResult

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-workspacepermissionevaluateresult
- 更新时间：2026-10-14 19:13:34

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 对应请求 workspaceIds 中的一项；顺序与请求 workspaceIds 一致 |  |
| workspaceId | string | 回显请求中的 workspace ID（trim 后） | ws-1234567890abcdef |
| workspaceFound | boolean | 当前租户下是否解析到该 workspace；为 false 时各 permissions 一般为 allowed: false，不会调用 RAM |  |
| permissions | array | 各 action 的校验结果；顺序与请求 actions 一致 |  |
|  | [WorkspacePermissionItem](WorkspacePermissionItem.md) | 权限评估结果。 |  |
