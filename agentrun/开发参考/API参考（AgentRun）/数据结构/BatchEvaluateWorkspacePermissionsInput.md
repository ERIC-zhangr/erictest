# BatchEvaluateWorkspacePermissionsInput

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-batchevaluateworkspacepermissionsinput
- 更新时间：2026-10-15 10:41:05

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 控制面前端批量鉴权探测入参；workspaceIds 与 actions 均不可为空数组；两者乘积不超过 200 |  |
| workspaceIds | array | Workspace 资源 ID 列表（UUID 字符串）；顺序与响应 results 一致；上限 50 条 |  |
|  | string | 工作空间 ID。 | ws-1234567890abcdef |
| actions | array | RAM List 类 action 列表；支持带 agentrun: 前缀或不带（服务端归一化）；顺序与每条 permissions 一致；上限 20 条 |  |
|  | string | 权限操作。 | agentrun:GetWorkspace |
