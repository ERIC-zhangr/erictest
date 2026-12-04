# WorkspacePermissionItem

- 来源：https://help.aliyun.com/zh/agentrun/api-agentrun-2025-09-10-workspacepermissionitem
- 更新时间：2026-10-14 19:13:21

| **名称** | **类型** | **描述** | **示例值** |
| --- | --- | --- | --- |
|  | object | 对应请求 actions 中的一项；顺序与请求 actions 一致 |  |
| action | string | 归一化后的 RAM action，始终含 agentrun: 前缀，如 agentrun:ListTemplates | agentrun:GetWorkspace |
| allowed | boolean | RAM 判定通过为 true；workspace 不存在、非法/不支持 action、RAM SDK 报错等均为 false |  |
| message | string | 人类可读原因；通过时通常为空字符串 | 操作成功 |
| accessDeniedDetail | AccessDeniedDetail | RAM 明确拒绝且可构造 detail 时返回；通过或非 RAM 拒绝场景省略 |  |
